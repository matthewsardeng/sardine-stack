#!/usr/bin/env python3
"""Deterministic README.md quality auditor for sardine-readme (v4.1.0).

Checks:
1. Zero U+2014 em dashes and zero AI-slop hype filler words.
2. Zero broken local relative links or image sources.
3. Curated flat action buttons (<= 5 static img.shields.io/badge/ buttons),
   zero dynamic stat/clutter badges, and zero bare middot text nav bars.
4. Full-width HTML tables (no Markdown pipe tables, <th width> numeric summing
   to >= 960, recommended 1260) and zero Column 1 blue-link walls.
5. Zero obvious keyword-stuffing tag dumps (>= 8 short comma-separated tags).
6. Zero duplicate video + static image previews under ## Preview / ## Demo.
7. Zero leftover placeholder markers.
8. Advisories for missing ## License section and >160 lines outside <details>.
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
SHIELDS_STATIC_RE = re.compile(r"img\.shields\.io/badge/", re.IGNORECASE)
DYNAMIC_BADGE_RE = re.compile(
    r"(?:img\.shields\.io/(?:github|npm|pypi|crates|coveralls|codecov|travis|circleci|david|snyk|badge-?stats|endpoint)/"
    r"|github-readme-stats|komarev\.com|visitor-badge|hits\.seeyoufarm)",
    re.IGNORECASE,
)
CENTERED_P_RE = re.compile(r"<p\b[^>]*align=[\"']center[\"'][^>]*>(.*?)</p>", re.S | re.IGNORECASE)
USER_ATT_RE = re.compile(r"https://github\.com/user-attachments/assets/[A-Za-z0-9-]+")
HTML_TABLE_RE = re.compile(r"<table\b[^>]*>(.*?)</table>", re.S | re.IGNORECASE)
TR_RE = re.compile(r"<tr\b[^>]*>(.*?)</tr>", re.S | re.IGNORECASE)
TH_RE = re.compile(r"<th\b([^>]*)>", re.S | re.IGNORECASE)
TH_WIDTH_RE = re.compile(r"""\bwidth=["']?(\d+)["']?(?:\s|$|/)""", re.IGNORECASE)
FIRST_TD_LINK_RE = re.compile(r"<td\b[^>]*>\s*(?:<strong>)?\s*<a\b", re.S | re.IGNORECASE)


def strip_code_fences(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def strip_fences_and_inline_code(text: str) -> str:
    text = strip_code_fences(text)
    text = re.sub(r"`[^`\n]+`", "", text)
    return text


def audit_badges_and_nav(raw_no_fences: str) -> list[str]:
    issues: list[str] = []

    static_count = len(SHIELDS_STATIC_RE.findall(raw_no_fences))
    if static_count > 5:
        issues.append(
            f"badge wall ({static_count} > 5); keep at most 5 curated flat action buttons"
        )

    for m in DYNAMIC_BADGE_RE.finditer(raw_no_fences):
        issues.append(f"dynamic stat/clutter badge URL '{m.group(0)}'")

    for m in CENTERED_P_RE.finditer(raw_no_fences):
        body = m.group(1)
        has_middot = ("&middot;" in body) or ("\u00b7" in body)
        has_link = bool(re.search(r"<a\s+href=", body, re.IGNORECASE))
        has_shields = bool(SHIELDS_STATIC_RE.search(body))
        if has_middot and has_link and not has_shields:
            issues.append(
                "bare middot text nav bar; style top nav/contact links as curated flat action buttons"
            )

    return issues


def audit_tables(raw_no_fences: str) -> list[str]:
    issues: list[str] = []

    lines = raw_no_fences.splitlines()
    for i in range(len(lines) - 1):
        cur = lines[i].strip()
        nxt = lines[i + 1].strip()
        if cur.startswith("|") and re.match(r"^\|\s*:?-{2,}:?\s*\|", nxt):
            issues.append(
                f"L{i + 1}: Markdown pipe table shrink-wraps on GitHub; use full-width HTML <table> with <th width=\"...\"> summing to 1260"
            )

    for m in HTML_TABLE_RE.finditer(raw_no_fences):
        table_html = m.group(1)
        line_no = raw_no_fences.count("\n", 0, m.start()) + 1

        thead_m = re.search(r"<thead\b[^>]*>(.*?)</thead>", table_html, re.S | re.IGNORECASE)
        header_scope = thead_m.group(1) if thead_m else table_html
        first_tr = TR_RE.search(header_scope)
        if first_tr:
            ths = TH_RE.findall(first_tr.group(1))
            if ths:
                widths: list[int] = []
                missing_width = False
                for attrs in ths:
                    wm = TH_WIDTH_RE.search(attrs)
                    if wm:
                        widths.append(int(wm.group(1)))
                    else:
                        missing_width = True
                if missing_width or sum(widths) < 960:
                    issues.append(
                        f"L{line_no}: HTML table must set pixel <th width=\"...\"> summing to >= 960 (recommended 1260) so GitHub renders it full width"
                    )

        tbody_m = re.search(r"<tbody\b[^>]*>(.*?)</tbody>", table_html, re.S | re.IGNORECASE)
        data_rows = TR_RE.findall(tbody_m.group(1)) if tbody_m else TR_RE.findall(table_html)[1:]
        link_rows = 0
        for row_html in data_rows:
            if FIRST_TD_LINK_RE.match(row_html.lstrip()):
                link_rows += 1
        if link_rows >= 3:
            issues.append(
                f"L{line_no}: table column 1 blue-link wall ({link_rows} linked rows); use neutral monospace or bold identifiers"
            )

    return issues


def find_keyword_stuffing(no_code: str) -> list[str]:
    warnings: list[str] = []
    for i, line in enumerate(no_code.splitlines(), 1):
        s = line.strip()
        if not s or s.startswith(("|", "#", "<", ">", "```", "http", "- ", "* ")):
            continue
        # Remove parenthetical lists to avoid flagging normal enum examples.
        stripped = re.sub(r"\([^)]*\)", "", s)
        for sent in re.split(r"(?<=[.!?])\s+", stripped):
            parts = [p.strip() for p in sent.split(",") if p.strip()]
            if len(parts) >= 8 and sum(1 for p in parts if len(p.split()) <= 3) >= 7:
                warnings.append(f"L{i}: possible keyword stuffing ({len(parts)} comma-separated fragments)")
    return warnings


def audit_file(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    raw = path.read_text(encoding="utf-8")
    no_fences = strip_code_fences(raw)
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

    # 5. Curated flat action buttons & zero badge walls
    for issue in audit_badges_and_nav(no_fences):
        errors.append(f"{path.name}: {issue}")

    # 6. Full-width quiet HTML tables & zero column 1 link walls
    for issue in audit_tables(no_fences):
        errors.append(f"{path.name}:{issue}")

    # 7. Duplicate video + static image preview under ## Preview / ## Demo
    sections = re.split(r"(?m)^##\s+", raw)
    for sec in sections[1:]:
        title = sec.splitlines()[0].strip().lower()
        if title in ("preview", "demo"):
            has_video = bool(USER_ATT_RE.search(sec))
            has_img = bool(re.search(r"!\[|<img\b", sec, re.IGNORECASE))
            if has_video and has_img:
                errors.append(f"{path.name}: '## {title.title()}' mixes video embed with static image")

    # 8. Advisories: keyword stuffing, License section, length outside <details>
    for w in find_keyword_stuffing(no_code):
        warnings.append(f"{path.name}:{w}")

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
