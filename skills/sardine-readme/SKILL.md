---
name: sardine-readme
description: "Layman-first, scannable README.md files and bespoke banners for apps, libraries, and profiles with flat action buttons and video embeds."
license: MIT
metadata:
  version: "2.5.0"
---

# Sardine README

Author or polish concise, scannable, layman-first `README.md` files grounded in real repository state, with curated flat action buttons, default Luminous Mist Diagonal banners (`1600x533`) and embed previews (`1200x630`), video-only embeds, zero AI slop, and zero em dashes.

**Prerequisites:** Follow `sardine-prose` (User-Facing Layman Register up top, Engineering Spec Register for dev commands, zero `U+2014` em dashes). Read [references/banner-craft.md](references/banner-craft.md) whenever creating or upgrading a banner or OG preview, and [references/readme-templates.md](references/readme-templates.md) for micro-skeletons and full section outlines.

## 1. Repo Scan & Optional-Asset Intake

1. **Inspect first:** Read existing `README.md`, manifests (`package.json`, `Cargo.toml`, `pyproject.toml`), `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`, build scripts, and media folders. Never invent assets, links, commands, or features.
2. **One concise intake prompt:** Unless all media/links were already supplied, confirm optional header visuals, demo media, and action links once (listing any existing repo media). State every visual is optional; omit absent slots cleanly with zero placeholders or `TODO`s.

## 2. Header, Action Buttons & Media Policy

- **Banner / `<picture>` first (when present):** Default project banners (`1600x533`) and website embed previews (`1200x630`) use Luminous Mist Diagonal PNG (`Dark Tactile Studio` saved as an alternative). Use `<picture>` with `prefers-color-scheme: dark` when light/dark SVG variants exist. Text-first fallback: `# <Project Name>` plus a 1-2 sentence plain-English summary.
- **Curated flat action buttons:** Single centered row of **up to 5 purposeful flat `shields.io` buttons** (`?style=flat&logo=...&logoColor=white`) pointing to verified destinations (primary accent lead CTA + neutral/charcoal secondaries). Never pad redundant links (like a `LICENSE` button when `## License` exists).
- **Strict anti-clutter:** Ban CI/coverage/stars/version/visitor badge walls, GitHub stats cards, emoji headings, divider spam, and invented metrics.
- **Video-only Preview / Demo embeds:** Place a bare `https://github.com/user-attachments/assets/<uuid>` URL on its own line under `## Preview` or `## Demo` with **zero redundant static thumbnail** above or beside it. To upload a demo MP4, encode under 10 MB (`yuv420p`, `bt709`, `+faststart`), stage it in `browser_sandbox/uploads/`, upload via a discarded GitHub draft markdown field (such as a classic PR/commit comment box `<file-attachment>`, never submitted) using the `browser` subagent, verify playback, and commit the URL via PR.

## 3. Layman-First Copy Layering & 3 Adaptive Modes

Write the top half of every README in straightforward everyday English so a first-time non-technical visitor grasps value and how to try it within 10 seconds. Tuck dev commands and build instructions near the bottom; move long manuals into `docs/`. Choose the matching mode from [references/readme-templates.md](references/readme-templates.md):
- **Mode A (End-User App / Product):** Banner + actions, optional notice, video-only preview, plain-English outcomes, fastest user install/try path, requirements, docs, dev setup at bottom, SPDX license.
- **Mode B (Library / CLI / Skill Pack):** Summary, compact capability table/bullets, install, 1-3 runnable examples (`<details>` for >8-row tables), customization, SPDX license.
- **Mode C (GitHub Profile README):** Light/dark `<picture>` banner, 2-3 sentence bio, flat contact buttons, concise scannable tables (~30-60 lines total).

## 4. Verification Gate

- Run `python3 <sardine-prose-dir>/scripts/check-prose.py --readme <path/to/README.md>` (zero `U+2014` em dashes, zero AI-slop filler, zero broken relative links).
- For PNG banners/OG previews: verify exact dimensions (`1600x533` / `1200x630`) and visually inspect via `read_file`.
- For SVG banners: run `node <sardine-readme-dir>/scripts/render-banner.mjs <banner.svg> [banner-dark.svg] --out /tmp/banner-verify` and inspect light, `#0d1117` dark, and reduced-motion PNGs via `read_file`.
- Confirm scannability: layman-first up top, dev details at bottom, typically 40-150 lines outside `<details>` (30-60 for Profile), zero badge walls, zero duplicate video+image previews.

**Iron Gate:** Never leave placeholder media, broken relative links, clutter badge walls, duplicate video+image previews, unverified install commands, AI slop, or em dashes in a README.
