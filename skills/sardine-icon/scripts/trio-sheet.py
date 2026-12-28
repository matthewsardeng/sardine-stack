#!/usr/bin/env python3
"""Render a 3-version side-by-side comparison sheet (App-Icon, Logo, Sardine Hybrid).

Outputs a crisp self-contained HTML board and, when headless Chromium/Brave/Chrome
is available, captures a high-DPI PNG (1440x820) for immediate visual inspection.
Zero third-party Python dependencies.
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

BROWSER_CANDIDATES = (
    "chromium",
    "chromium-browser",
    "google-chrome",
    "brave",
    "brave-browser",
)


def audit_svg(svg_text: str) -> dict[str, object]:
    paths = len(re.findall(r"<(?:path|circle|rect|ellipse|polygon|polyline|line)\b", svg_text, re.I))
    has_text = bool(re.search(r"<text\b", svg_text, re.I))
    has_filter = bool(re.search(r"<filter\b", svg_text, re.I))
    has_image = bool(re.search(r"<image\b", svg_text, re.I))
    flags = []
    if has_text:
        flags.append("live <text>")
    if has_filter:
        flags.append("filter")
    if has_image:
        flags.append("raster <image>")
    return {
        "primitives": paths,
        "flags": flags,
        "clean": len(flags) == 0,
    }


def inline_svg(raw: str, size: int) -> str:
    cleaned = re.sub(r"<\?xml[^>]*\?>", "", raw).strip()
    cleaned = re.sub(r"<!DOCTYPE[^>]*>", "", cleaned, flags=re.I).strip()
    if re.search(r"<svg\b[^>]*\bwidth=", cleaned, re.I):
        cleaned = re.sub(r'\bwidth="[^"]*"', f'width="{size}"', cleaned, count=1)
    else:
        cleaned = re.sub(r"<svg\b", f'<svg width="{size}"', cleaned, count=1, flags=re.I)
    if re.search(r"<svg\b[^>]*\bheight=", cleaned, re.I):
        cleaned = re.sub(r'\bheight="[^"]*"', f'height="{size}"', cleaned, count=1)
    else:
        cleaned = re.sub(r"<svg\b", f'<svg height="{size}"', cleaned, count=1, flags=re.I)
    return cleaned


def build_html(title: str, items: list[tuple[str, str, str, str, dict[str, object]]]) -> str:
    cards_html = []
    for label, name, idea, raw_svg, stats in items:
        badge = "clean vector" if stats["clean"] else ", ".join(stats["flags"])
        badge_cls = "ok" if stats["clean"] else "warn"
        squircle_cls = "squircle" if label == "A" else "mark-box"
        cards_html.append(
            f"""
            <article class="card">
              <div class="card-head">
                <span class="ver">{html.escape(label)}</span>
                <span class="name">{html.escape(name)}</span>
              </div>
              <div class="hero-stage">
                <div class="{squircle_cls}">{inline_svg(raw_svg, 192)}</div>
              </div>
              <div class="ladder">
                <div class="tile light"><span class="sz">64</span>{inline_svg(raw_svg, 64)}</div>
                <div class="tile dark"><span class="sz">64</span>{inline_svg(raw_svg, 64)}</div>
                <div class="tile light sm"><span class="sz">16</span>{inline_svg(raw_svg, 16)}</div>
                <div class="tile dark sm"><span class="sz">16</span>{inline_svg(raw_svg, 16)}</div>
              </div>
              <p class="idea">{html.escape(idea)}</p>
              <div class="meta">
                <span>{stats["primitives"]} primitives</span>
                <span class="{badge_cls}">{html.escape(str(badge))}</span>
              </div>
            </article>"""
        )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>{html.escape(title)} Trio Sheet</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1440px; height: 820px; overflow: hidden;
    background: #FFFFFF; color: #09090B;
    font-family: "Plus Jakarta Sans", "Inter", system-ui, -apple-system, sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  main {{ padding: 48px 56px; display: flex; flex-direction: column; gap: 32px; height: 100%; }}
  header {{ display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1px solid #E4E4E7; padding-bottom: 18px; }}
  h1 {{ font-size: 32px; font-weight: 800; letter-spacing: -0.03em; }}
  .sub {{ font-size: 14px; color: #52525B; font-weight: 500; }}
  .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; flex: 1; }}
  .card {{
    border: 1px solid #E4E4E7; border-radius: 20px; padding: 24px;
    display: flex; flex-direction: column; gap: 18px; background: #FFFFFF;
  }}
  .card-head {{ display: flex; align-items: center; gap: 12px; }}
  .ver {{
    width: 30px; height: 30px; border-radius: 9px; background: #09090B; color: #FFFFFF;
    font-size: 14px; font-weight: 800; display: inline-flex; align-items: center; justify-content: center;
  }}
  .name {{ font-size: 19px; font-weight: 700; letter-spacing: -0.02em; }}
  .hero-stage {{
    height: 290px; border-radius: 16px; background: #F4F4F5;
    display: flex; align-items: center; justify-content: center;
  }}
  .squircle {{
    width: 192px; height: 192px; border-radius: 44px; overflow: hidden;
    box-shadow: 0 18px 36px rgba(9, 9, 11, 0.14);
    display: flex; align-items: center; justify-content: center; background: #FFFFFF;
  }}
  .mark-box {{
    width: 192px; height: 192px; display: flex; align-items: center; justify-content: center;
  }}
  .ladder {{ display: grid; grid-template-columns: 1fr 1fr 0.72fr 0.72fr; gap: 10px; }}
  .tile {{
    position: relative; height: 104px; border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    border: 1px solid #E4E4E7;
  }}
  .tile.light {{ background: #FFFFFF; color: #09090B; }}
  .tile.dark {{ background: #0D1117; border-color: #30363D; color: #F0F6FC; }}
  .sz {{
    position: absolute; top: 8px; left: 10px; font-size: 10px; font-weight: 600;
    font-family: "JetBrains Mono", monospace; opacity: 0.55;
  }}
  .idea {{ font-size: 14px; line-height: 1.45; color: #3F3F46; min-height: 44px; }}
  .meta {{
    margin-top: auto; padding-top: 12px; border-top: 1px solid #F4F4F5;
    display: flex; justify-content: space-between; font-size: 12px;
    font-family: "JetBrains Mono", monospace; color: #52525B;
  }}
  .ok {{ color: #0B7A6E; font-weight: 700; }}
  .warn {{ color: #B91C1C; font-weight: 700; }}
</style>
</head>
<body>
  <main>
    <header>
      <h1>{html.escape(title)}</h1>
      <div class="sub">Pick A, B, C, or request a remix before exporting the icon kit</div>
    </header>
    <section class="grid">{"".join(cards_html)}</section>
  </main>
</body>
</html>
"""


def find_browser() -> str | None:
    for name in BROWSER_CANDIDATES:
        hit = shutil.which(name)
        if hit:
            return hit
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Build 3-version icon comparison sheet.")
    parser.add_argument("--a", required=True, help="Version A SVG (App-Icon Craft)")
    parser.add_argument("--b", required=True, help="Version B SVG (Logo-Design Vector)")
    parser.add_argument("--c", required=True, help="Version C SVG (Sardine Hybrid)")
    parser.add_argument("--title", default="Icon Concepts", help="Sheet title")
    parser.add_argument(
        "--names",
        nargs=3,
        default=["App-Icon Craft", "Logo-Design Vector", "Sardine Hybrid"],
        help="3 concept names",
    )
    parser.add_argument(
        "--ideas",
        nargs=3,
        default=[
            "Layered squircle icon built for platform depth and 64px clarity.",
            "Pure geometric identity mark built for 16px monochrome and vector scale.",
            "Hybrid fusing app-icon presence with crisp high-contrast vector geometry.",
        ],
        help="3 one-line concept descriptions",
    )
    parser.add_argument("--out", required=True, help="Output .png or .html path")
    args = parser.parse_args()

    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    html_path = out_path.with_suffix(".html") if out_path.suffix.lower() == ".png" else out_path

    paths = [Path(args.a).resolve(), Path(args.b).resolve(), Path(args.c).resolve()]
    items = []
    for label, p, name, idea in zip(("A", "B", "C"), paths, args.names, args.ideas):
        if not p.is_file():
            print(f"Error: SVG not found: {p}", file=sys.stderr)
            return 2
        raw = p.read_text(encoding="utf-8")
        stats = audit_svg(raw)
        items.append((label, name, idea, raw, stats))
        flag_str = "clean" if stats["clean"] else ",".join(stats["flags"])
        print(f"  [{label}] {p.name}: {stats['primitives']} primitives ({flag_str})")

    html_path.write_text(build_html(args.title, items), encoding="utf-8")

    if out_path.suffix.lower() == ".png":
        browser = find_browser()
        if not browser:
            print(f"HTML written (no headless browser found for PNG): {html_path}")
            return 0
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=1440,820",
            f"--screenshot={out_path}",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if res.returncode != 0 or not out_path.is_file():
            print(f"HTML written (browser capture failed): {html_path}", file=sys.stderr)
            if res.stderr:
                print(res.stderr[:400], file=sys.stderr)
            return 1
        print(f"OK: rendered trio sheet PNG -> {out_path} ({out_path.stat().st_size} B)")
    else:
        print(f"OK: wrote trio sheet HTML -> {html_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
