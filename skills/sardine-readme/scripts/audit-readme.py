#!/usr/bin/env python3
"""Deterministic README.md quality auditor for sardine-readme.

Checks:
1. Zero U+2014 em dashes and zero AI-slop hype filler words.
2. Zero broken local relative links or image sources.
3. No badge walls (>5 shields.io images).
4. No duplicate video + static image previews under ## Preview / ## Demo.
5. No leftover placeholder markers (TBD, COMING SOON, <placeholder>).
6. Advisories for missing ## License section and >160 lines outside <details>.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SLOP_WORDS = (
    "delve",
    "tapestry",
    "seamless",
    "seamlessly",
    "robust",
    "comprehensive",
    "leverage",
    "empower",
    "game-changer",
    "cutting-edge",
    "elevate",
    "unlock",
    "streamline",
    "effortless",
    "supercharge",
    "revolutionize",
)

PLACEHOLDER_RE = re.compile(
    r"(?:\bTBD\b|\bCOMING\s+SOON\b|<live-url>|<ACCENT_HEX>|<asset-uuid>|<Project>)",
    re.IGNORECASE,
)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
HTML_ATTR_RE = re.compile(r"""(?:src|href|srcset)=["']([^"'#]+)(?:#[^"']*)?["']""", re.IGNORECASE)
SHIELDS_RE = re.compile(r"img\.shields\.io/badge/", re.IGNORECASE)
USER_ATT_RE = re.compile(r"https://github\.com/user-attachments/assets/[A-Za-z0-9-]+")


def strip_fences_and_inline_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]+`", "", text)
    return text


def audit_file(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    raw = path.read_text(encoding="utf-8")
    no_code = strip_fences_and_inline_code(raw)

    # 1. Em dashes
    for i, line in enumerate(no_code.splitlines(), 1):
        if "\u2014" in line:
            errors.append(f"{path.name}:L{i}: forbidden U+2014 em dash")

    # 2. AI slop words
    for word in SLOP_WORDS:
        if re.search(rf"\b{re.escape(word)}\b", no_code, re.IGNORECASE):
            errors.append(f"{path.name}: AI-slop filler word '{word}'")

    # 3. Placeholder markers
    for m in PLACEHOLDER_RE.finditer(no_code):
        errors.append(f"{path.name}: leftover placeholder '{m.group(0)}'")

    # 4. Broken relative links & images
    base = path.parent
    checked: set[str] = set()
    for target in MD_LINK_RE.findall(raw) + HTML_ATTR_RE.findall(raw):
        if target in checked:
            continue
        checked.add(target)
        if re.match(r"^(?:https?:|mailto:|data:|#)", target, re.IGNORECASE):
            continue
        if "<" in target or ">" in target:
            continue
        resolved = (base / target).resolve()
        if not resolved.exists():
            errors.append(f"{path.name}: broken relative link '{target}'")

    # 5. Badge wall (> 5 shields.io badges)
    badge_count = len(SHIELDS_RE.findall(raw))
    if badge_count > 5:
        errors.append(f"{path.name}: badge wall ({badge_count} shields.io badges, max 5)")

    # 6. Duplicate video + static image preview under ## Preview / ## Demo
    sections = re.split(r"(?m)^##\s+", raw)
    for sec in sections[1:]:
        title = sec.splitlines()[0].strip().lower()
        if title in ("preview", "demo"):
            has_video = bool(USER_ATT_RE.search(sec))
            has_img = bool(re.search(r"!\[|<img\b", sec, re.IGNORECASE))
            if has_video and has_img:
                errors.append(f"{path.name}: '## {title.title()}' mixes video embed with static image")

    # 7. Advisories: License section & length outside <details>
    if not re.search(r"(?im)^##\s+license\b", raw):
        warnings.append(f"{path.name}: missing '## License' section")

    outside_details = re.sub(r"<details\b.*?</details>", "", raw, flags=re.S | re.IGNORECASE)
    line_count = len(outside_details.splitlines())
    if line_count > 160:
        warnings.append(f"{path.name}: {line_count} lines outside <details> (recommended <= 150)")

    return errors, warnings


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: audit-readme.py <README.md> [more READMEs...]", file=sys.stderr)
        return 2

    total_err = 0
    total_warn = 0
    for arg in sys.argv[1:]:
        p = Path(arg).resolve()
        if not p.is_file():
            print(f"ERROR: file not found: {arg}", file=sys.stderr)
            return 2
        errs, warns = audit_file(p)
        total_err += len(errs)
        total_warn += len(warns)
        for e in errs:
            print(f"  [ERROR] {e}")
        for w in warns:
            print(f"  [WARN]  {w}")

    status = "PASS" if total_err == 0 else "FAIL"
    print(f"{status}: audited {len(sys.argv) - 1} README(s), {total_err} error(s), {total_warn} warning(s)")
    return 0 if total_err == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
