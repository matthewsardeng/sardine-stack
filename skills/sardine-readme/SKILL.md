---
name: sardine-readme
description: "Pure Typographic Minimal README.md files: centered text nav, quiet link-free tables, zero badges, zero keyword stuffing, video-only embeds, and audit-readme.py QA."
license: MIT
metadata:
  version: "4.0.0"
---

# Sardine README (v4.0.0)

Author clean, scannable, **Pure Typographic Minimal** `README.md` files grounded strictly in verified repository facts. Follow `sardine-prose` (plain everyday English up top, specs tucked cleanly below, zero `U+2014` em dashes). Delegate banner and OG preview creation to `sardine-cover`. Load [references/readme-templates.md](references/readme-templates.md) for templates and mode outlines.

## 1. Fact-First Repo Scan

1. Read existing `README.md`, manifests, `LICENSE`, `CONTRIBUTING.md`, scripts, and media folders first. Never invent features, links, or commands.
2. Unless media/links are already supplied, send one short intake message listing existing media found and confirming optional banner, preview video, and links. Omit absent slots cleanly with zero placeholders.

## 2. Pure Typographic Minimal Design Policy

- **Header:** Project banner (`assets/banner.png`), dual-theme `<picture>` (`prefers-color-scheme: dark`), or text-first `# <Project>` + 1-2 sentence plain-English summary.
- **Centered typographic nav bar (ZERO `shields.io` badges):** Replace all badge rows with up to 5 plain centered text links separated by middle dots (`<a href="...">Label</a> &nbsp;&middot;&nbsp; ...`). Never render `img.shields.io` badges, CI/coverage/star counters, stats widgets, or emoji headings.
- **Quiet, cohesive tables (ZERO Column 1 blue-link walls):** Keep tables to 2-3 columns with concise 1-line descriptions (`<= 15` words/cell). Style Column 1 in neutral monospace (`` `id` ``) or neutral bold (`**Name**`). Put one quiet folder link beneath the table or short plain links in the final column.
- **Avoid keyword stuffing:** Write for human readers, not search scrapers. Lead with 1-2 natural sentences explaining what the project does and who it helps. Ban comma-stuffed SEO tag dumps, hype adjectives, and repetitive synonyms.
- **Sentence-case headings & clean folding:** Use uniform sentence case (`## Preview`, `## What <Project> does`, `## Install`, `## Guides`, `## License`). Fold long `Building from source`, `Development commands`, and script reference tables inside `<details><summary>...</summary>...</details>`.
- **Video-only `## Preview`:** Place the bare `https://github.com/user-attachments/assets/<uuid>` URL on its own line with zero duplicate static thumbnails. (Upload `< 10 MB` `yuv420p` `bt709` `+faststart` MP4 via a discarded classic GitHub `<file-attachment>` draft comment using the `browser` subagent, verify playback, and commit via PR.)

## 3. Layman-First Layering (3 Modes)

Match the repository using [references/readme-templates.md](references/readme-templates.md):
- **Mode A (App / Product):** Banner + text nav, optional callout, video-only `## Preview`, plain-English outcomes, fastest user install/try path, requirements, guides, folded build commands, SPDX license.
- **Mode B (Library / CLI / Skill Pack):** Banner + text nav, 1-2 sentence summary, optional `## Built with ...` showcase (flagship video + folded clips), quiet link-free capability table, install, folded scripts table, license.
- **Mode C (GitHub Profile):** Dual-theme `<picture>` cards, centered typographic contact links, compact `## Selected work` table (neutral bold Column 1).

## 4. Deterministic Verification Gate

```bash
python3 <sardine-readme-dir>/scripts/audit-readme.py <path/to/README.md>
python3 <sardine-prose-dir>/scripts/check-prose.py --readme <path/to/README.md>
```
Verify generated PNG banners (`1600x533`), OG cards (`1200x630`), and SVG banners via `sardine-cover`.

**Iron Gate:** Zero `shields.io` badges, zero Column 1 blue-link walls, zero keyword stuffing, zero placeholders, zero broken links, zero mixed video+image previews, zero AI slop, and zero em dashes.
