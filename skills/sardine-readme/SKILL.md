---
name: sardine-readme
description: "Layman-first README.md files, flat action buttons, video-only embeds, and deterministic audit-readme.py QA."
license: MIT
metadata:
  version: "3.1.0"
---

# Sardine README (v3.1.0)

Build crisp, scannable, layman-first `README.md` files grounded in verified repository facts. Follow `sardine-prose` (plain everyday English up top, exact specs at bottom, zero `U+2014` em dashes). Delegate banner and website OG/embed preview art creation and verification to `sardine-cover`. Load [references/readme-templates.md](references/readme-templates.md) for skeletons and mode outlines.

## 1. Fact-First Repo Scan

1. Read existing `README.md`, manifests (`package.json`, `Cargo.toml`, `pyproject.toml`), `LICENSE`, `CONTRIBUTING.md`, scripts, and media folders first. Never invent features, links, or commands.
2. Unless all media/links were already supplied, send one concise intake message listing existing media found and confirming optional banner, demo video, and action links. Omit absent slots cleanly with zero placeholder markers.

## 2. 5-Second Above-the-Fold & Media Policy

- **Header:** Embed existing project banners (`assets/banner.png`), `<picture>` (`prefers-color-scheme: dark`) dual-theme SVG pairs, or text-first `# <Project>` + 1-2 sentence plain-English summary. When creating or refreshing a banner or website OG preview card, invoke `sardine-cover`.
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
- **Banners / OG cards:** Verify generated PNG banners (`1600x533`), OG cards (`1200x630`), and SVG banners via `sardine-cover`.

**Iron Gate:** Never ship placeholders, broken relative links, badge walls (`> 5`), mixed video+image previews, unverified commands, AI slop, or em dashes.
