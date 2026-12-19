#!/usr/bin/env python3
"""Zero-dependency pre-commit / pre-push diff preflight for debug probes, secrets, AI trailers, and em dashes."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

DEBUG_PATTERNS = (
    (re.compile(r"\[DEBUG-[A-Za-z0-9_-]+\]"), "temporary [DEBUG-*] probe"),
    (re.compile(r"\bdebugger\s*;"), "debugger statement"),
    (re.compile(r"\bdbg!\s*\("), "Rust dbg!() macro"),
    (re.compile(r"\bbreakpoint\s*\("), "Python breakpoint() call"),
)

SECRET_PATTERNS = (
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"), "private key block"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key ID"),
    (re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"), "GitHub personal access token"),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"), "GitHub fine-grained token"),
    (re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"), "API secret key (sk-...)"),
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"), "Slack token"),
)

SOFT_PATTERNS = (
    (re.compile(r"\bconsole\.log\s*\("), "added console.log()"),
    (re.compile(r"\b(?:TODO|FIXME)\b"), "added TODO/FIXME"),
)

AI_TRAILER_RE = re.compile(
    r"^\s*Co-Authored-By:.*\b(?:Claude|Copilot|OpenAI|ChatGPT|Gemini|Antigravity|Cursor|noreply@anthropic\.com)\b",
    re.I | re.M,
)

ENV_SAFE_SUFFIXES = (".example", ".sample", ".template", ".dist")
DOC_EXTS = {".md", ".txt"}


def run_git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        text=True,
        capture_output=True,
        check=False,
    )


def resolve_base(repo: Path, explicit_base: str | None) -> str | None:
    if explicit_base:
        res = run_git(repo, "rev-parse", "--verify", explicit_base)
        return explicit_base if res.returncode == 0 else None
    for candidate in ("main", "master", "origin/main", "origin/master"):
        res = run_git(repo, "rev-parse", "--verify", candidate)
        if res.returncode == 0:
            return candidate
    return None


def scan_added_diff(diff_text: str, strict: bool) -> tuple[int, int]:
    errors = 0
    warnings = 0
    current_file = ""
    lineno = 0

    for line in diff_text.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:]
            continue
        if line.startswith("@@ "):
            m = re.search(r"\+(\d+)", line)
            lineno = int(m.group(1)) - 1 if m else 0
            continue
        if line.startswith("+") and not line.startswith("+++"):
            lineno += 1
            added = line[1:]
            if current_file.endswith("preflight-diff.py"):
                continue

            for pat, label in DEBUG_PATTERNS:
                if pat.search(added):
                    print(f"{current_file}:{lineno}: [ERROR] {label}")
                    errors += 1
            for pat, label in SECRET_PATTERNS:
                if pat.search(added):
                    print(f"{current_file}:{lineno}: [ERROR] potential secret leak ({label})")
                    errors += 1
            if Path(current_file).suffix.lower() in DOC_EXTS and "\u2014" in added:
                print(f"{current_file}:{lineno}: [ERROR] literal U+2014 em dash in doc diff")
                errors += 1
            for pat, label in SOFT_PATTERNS:
                if pat.search(added):
                    level = "ERROR" if strict else "WARN"
                    print(f"{current_file}:{lineno}: [{level}] {label}")
                    if strict:
                        errors += 1
                    else:
                        warnings += 1
        elif not line.startswith("-"):
            lineno += 1

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Preflight git branch diff for debug probes, secrets, AI trailers, and em dashes."
    )
    parser.add_argument("--repo", default=".", help="Target git repository root (default: .)")
    parser.add_argument("--base", default=None, help="Base branch or ref (default: main/master)")
    parser.add_argument("--strict", action="store_true", help="Treat soft warnings as errors")
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    if run_git(repo, "rev-parse", "--is-inside-work-tree").returncode != 0:
        print(f"[ERROR] not a git repository: {repo}", file=sys.stderr)
        return 1

    base = resolve_base(repo, args.base)
    errors = 0
    warnings = 0

    diff_chunks: list[str] = []
    if base:
        mb = run_git(repo, "merge-base", base, "HEAD")
        if mb.returncode == 0 and mb.stdout.strip():
            diff_chunks.append(run_git(repo, "diff", "--unified=0", f"{mb.stdout.strip()}...HEAD").stdout)
            log_res = run_git(repo, "log", f"{mb.stdout.strip()}..HEAD", "--format=%h%n%B%n---END---")
            for block in log_res.stdout.split("---END---"):
                block = block.strip()
                if not block:
                    continue
                sha = block.splitlines()[0]
                if AI_TRAILER_RE.search(block):
                    print(f"commit {sha}: [ERROR] forbidden AI Co-Authored-By trailer")
                    errors += 1
                if "\u2014" in block:
                    print(f"commit {sha}: [ERROR] literal U+2014 em dash in commit message")
                    errors += 1

    diff_chunks.append(run_git(repo, "diff", "--cached", "--unified=0").stdout)
    diff_chunks.append(run_git(repo, "diff", "--unified=0").stdout)

    for chunk in diff_chunks:
        if chunk.strip():
            errs, warns = scan_added_diff(chunk, args.strict)
            errors += errs
            warnings += warns

    untracked = run_git(repo, "ls-files", "--others", "--exclude-standard").stdout.splitlines()
    for rel in untracked:
        name = Path(rel).name
        if (name == ".env" or name.startswith(".env.")) and not name.endswith(ENV_SAFE_SUFFIXES):
            print(f"{rel}:0: [ERROR] untracked environment secret file")
            errors += 1

    status = "PASS" if errors == 0 else "FAIL"
    print(f"{status}: preflight checked {repo.name} (base={base or 'working-tree'}), {errors} error(s), {warnings} warning(s)")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
