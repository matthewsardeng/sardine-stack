---
name: sardine-readme
description: "Layman-first README.md files, flat action buttons, Luminous Mist banners, video-only embeds, and deterministic audit-readme.py QA."
license: MIT
metadata:
  version: "3.0.0"
---

# Sardine README (v3.0.0)

Build crisp, scannable, layman-first `README.md` files grounded in verified repository facts. Follow `sardine-prose` (plain everyday English up top, exact specs at bottom, zero `U+2014` em dashes). Load [references/banner-craft.md](references/banner-craft.md) for banners/OG cards and [references/readme-templates.md](references/readme-templates.md) for skeletons and mode outlines.

## 1. Fact-First Repo Scan

1. Read existing `README.md`, manifests (`package.json`, `Cargo.toml`, `pyproject.toml`), `LICENSE`, `CONTRIBUTING.md`, scripts, and media folders first. Never invent features, links, or commands.
2. Unless all media/links were already supplied, send one concise intake message listing existing media found and confirming optional banner, demo video, and action links. Omit absent slots cleanly with zero placeholder markers.

## 2. 5-Second Above-the-Fold & Media Policy

- **Header:** Default project banners (`1600x533`) and website OG cards (`1200x630`) use Luminous Mist Diagonal PNG (`Dark Tactile Studio` saved as alternative). Use `<picture>` (`prefers-color-scheme: dark`) for dual-theme SVG pairs. Text-first fallback: `# <Project>` + 1-2 sentence plain-English summary.
- **Curated flat action buttons:** Single centered row of **at most 5** flat `shields.io` buttons (`?style=flat&logo=...&logoColor=white`) linking only to verified destinations (primary accent CTA + charcoal/neutral secondaries). Never pad redundant links (`LICENSE` button when `## License` exists).
- **Zero clutter:** Ban CI/coverage/stars/version/visitor badge walls, GitHub stats widgets, emoji headings, divider spam, and invented stats.
- **Video-only Preview / Demo embeds:** Place the bare `https://github.com/user-attachments/assets/<uuid>` URL on its own line under `## Preview` or `## Demo` with **zero redundant static thumbnail**. To upload: encode `< 10 MB` (`yuv420p`, `bt709`, `+faststart`), stage in `browser_sandbox/uploads/`, upload via classic GitHub `<file-attachment>` draft comment box (never submitted) with the `browser` subagent, verify live playback, and commit via PR.

## 3. Layman-First Layering (3 Modes)

A first-time non-technical reader must understand what the project does and how to try it within 10 seconds. Keep dev/build commands at the bottom and long docs inside `docs/`. Select the matching outline from [references/readme-templates.md](references/readme-templates.md):
- **Mode A (App / Product):** Banner + actions, optional notice, video-only preview, plain-English outcomes, fastest user path, requirements, docs, dev commands, SPDX license.
- **Mode B (Library / CLI / Skill Pack):** Summary, compact capability list/table, install, 1-3 runnable examples (`<details>` for >8-row tables), customization, SPDX license.
- **Mode C (GitHub Profile):** Dual-theme `<picture>` banner, 2-3 sentence bio, flat contact buttons, concise scannable tables (~30-60 lines total).

## 4. Deterministic Verification Gate

```bash
python3 <sardine-readme-dir>/scripts/audit-readme.py <path/to/README.md>
python3 <sardine-prose-dir>/scripts/check-prose.py --readme <path/to/README.md>
```
- **PNG banners / OG cards:** Verify exact dimensions (`1600x533` / `1200x630`) and visually inspect via `read_file`.
- **SVG banners:** Run `node <sardine-readme-dir>/scripts/render-banner.mjs <banner.svg> [banner-dark.svg] --out /tmp/banner-verify` and inspect light, `#0d1117` dark, and reduced-motion PNGs.

**Iron Gate:** Never ship placeholders, broken relative links, badge walls (`> 5`), mixed video+image previews, unverified commands, AI slop, or em dashes.
