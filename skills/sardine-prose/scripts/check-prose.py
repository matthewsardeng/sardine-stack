#!/usr/bin/env python3
"""Check prose files and optional code comments for em dashes, AI-slop filler, and broken relative links."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

HARD_SLOP_WORDS = (
    "delve",
    "tapestry",
    "seamless",
    "seamlessly",
    "empower",
    "game-changer",
    "cutting-edge",
    "elevate",
    "unlock",
    "streamline",
    "effortless",
    "effortlessly",
    "supercharge",
    "revolutionize",
)

SOFT_SLOP_WORDS = (
    "robust",
    "comprehensive",
    "leverage",
)

THROAT_CLEARING = (
    re.compile(r"\bIn today's fast-paced\b", re.I),
    re.compile(r"\bIt(?:'s| is) important to note\b", re.I),
)

HARD_WORD_RE = re.compile(
    r"\b(" + "|".join(re.escape(w) for w in HARD_SLOP_WORDS) + r")\b", re.I
)
SOFT_WORD_RE = re.compile(
    r"\b(" + "|".join(re.escape(w) for w in SOFT_SLOP_WORDS) + r")\b", re.I
)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
QUOTED_EXAMPLE_RE = re.compile(r'"[^"]*"')
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_SRC_RE = re.compile(r"""(?:src|srcset)=["']([^"']+)["']""", re.I)

SKIP_DIRS = {".git", "node_modules", ".venv", "dist", "build", "target"}
TEXT_EXTS = {".md", ".txt"}
CODE_EXTS = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".rs", ".css", ".html"}

C_STYLE_COMMENT_RE = re.compile(r"//[^\n]*|/\*[\s\S]*?\*/")
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
PY_COMMENT_RE = re.compile(r"#[^\n]*|\"\"\"[\s\S]*?\"\"\"|'''[\s\S]*?'''")


def iter_files(targets: list[str], include_code: bool) -> list[Path]:
    allowed = TEXT_EXTS | CODE_EXTS if include_code else TEXT_EXTS
    files: list[Path] = []
    for raw in targets:
        path = Path(raw)
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            for root, dirs, names in os.walk(path):
                dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
                for name in sorted(names):
                    candidate = Path(root) / name
                    if candidate.suffix.lower() in allowed:
                        files.append(candidate)
        else:
            print(f"{raw}:0: [ERROR] path not found", file=sys.stderr)
    return files


def is_external_or_placeholder(target: str) -> bool:
    if not target or target.startswith(("http://", "https://", "mailto:", "#", "data:")):
        return True
    if "<" in target or ">" in target or "..." in target:
        return True
    return False


def check_code_comments(path: Path, strict: bool) -> tuple[int, int]:
    errors = 0
    warnings = 0
    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"{path}:0: [ERROR] could not read file: {exc}")
        return 1, 0

    ext = path.suffix.lower()
    if ext == ".py":
        pattern = PY_COMMENT_RE
    elif ext == ".html":
        pattern = HTML_COMMENT_RE
    else:
        pattern = C_STYLE_COMMENT_RE

    for match in pattern.finditer(content):
        block = match.group(0)
        start_line = content.count("\n", 0, match.start()) + 1
        for offset, line in enumerate(block.splitlines()):
            lineno = start_line + offset
            if "\u2014" in line:
                print(f"{path}:{lineno}: [ERROR] literal U+2014 em dash in comment/docstring")
                errors += 1
            cleaned = INLINE_CODE_RE.sub("", line)
            for word in HARD_WORD_RE.finditer(cleaned):
                print(f"{path}:{lineno}: [ERROR] banned AI-slop word '{word.group(1)}' in comment/docstring")
                errors += 1
            for word in SOFT_WORD_RE.finditer(QUOTED_EXAMPLE_RE.sub("", cleaned)):
                level = "ERROR" if strict else "WARN"
                print(f"{path}:{lineno}: [{level}] review context-dependent word '{word.group(1)}' in comment")
                if strict:
                    errors += 1
                else:
                    warnings += 1

    return errors, warnings


def check_prose_file(path: Path, check_links: bool, strict: bool) -> tuple[int, int]:
    errors = 0
    warnings = 0
    in_fence = False
    base_dir = path.parent

    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        print(f"{path}:0: [ERROR] could not read file: {exc}")
        return 1, 0

    for lineno, raw_line in enumerate(lines, start=1):
        stripped = raw_line.strip()
        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            continue

        if "\u2014" in raw_line:
            print(f"{path}:{lineno}: [ERROR] literal U+2014 em dash found")
            errors += 1

        if in_fence:
            continue

        if " \u2013 " in raw_line:
            print(f"{path}:{lineno}: [ERROR] U+2013 en dash used as clause separator")
            errors += 1

        prose = INLINE_CODE_RE.sub("", raw_line)
        for match in HARD_WORD_RE.finditer(prose):
            print(f"{path}:{lineno}: [ERROR] banned AI-slop word '{match.group(1)}'")
            errors += 1

        prose_unquoted = QUOTED_EXAMPLE_RE.sub("", prose)
        for pattern in THROAT_CLEARING:
            match = pattern.search(prose_unquoted)
            if match:
                print(f"{path}:{lineno}: [ERROR] throat-clearing phrase '{match.group(0)}'")
                errors += 1

        for match in SOFT_WORD_RE.finditer(prose_unquoted):
            level = "ERROR" if strict else "WARN"
            print(f"{path}:{lineno}: [{level}] review context-dependent word '{match.group(1)}'")
            if strict:
                errors += 1
            else:
                warnings += 1

        if check_links or path.name == "README.md":
            targets: list[str] = []
            for m in MD_LINK_RE.finditer(prose):
                targets.append(m.group(1))
            for m in HTML_SRC_RE.finditer(raw_line):
                targets.append(m.group(1).split(",")[0].strip().split()[0])

            for target in targets:
                if is_external_or_placeholder(target):
                    continue
                rel_path = target.split("#", 1)[0].split("?", 1)[0]
                if not rel_path:
                    continue
                resolved = (base_dir / rel_path).resolve()
                if not resolved.exists():
                    print(f"{path}:{lineno}: [ERROR] broken relative link '{target}'")
                    errors += 1

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check prose files and optional code comments for em dashes, AI-slop filler, and broken links."
    )
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument(
        "--readme",
        "--check-links",
        dest="check_links",
        action="store_true",
        help="Verify all relative Markdown links and HTML src/srcset paths",
    )
    parser.add_argument(
        "--code",
        action="store_true",
        help="Also scan comments and docstrings inside source code files",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat soft context-dependent word warnings as errors",
    )
    args = parser.parse_args()

    files = iter_files(args.paths, args.code)
    if not files:
        print("No matching files found.", file=sys.stderr)
        return 1

    total_errors = 0
    total_warnings = 0
    for fpath in files:
        if fpath.suffix.lower() in CODE_EXTS:
            errs, warns = check_code_comments(fpath, args.strict)
        else:
            errs, warns = check_prose_file(fpath, args.check_links, args.strict)
        total_errors += errs
        total_warnings += warns

    status = "PASS" if total_errors == 0 else "FAIL"
    print(f"{status}: scanned {len(files)} file(s), {total_errors} error(s), {total_warnings} warning(s)")
    return 0 if total_errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
