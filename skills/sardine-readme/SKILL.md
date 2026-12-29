---
name: sardine-readme
description: "Clean, layman-first README.md files: curated flat action buttons, full-width quiet tables, zero badge walls or keyword stuffing, video-only embeds, and audit-readme.py QA."
license: MIT
metadata:
  version: "4.1.0"
---

# Sardine README (v4.1.0)

Author clean, scannable, layman-first `README.md` files grounded strictly in verified repository facts. Follow `sardine-prose` (plain everyday English up top, specs tucked cleanly below, zero `U+2014` em dashes). Delegate banner and OG preview creation to `sardine-cover`. Load [references/readme-templates.md](references/readme-templates.md) for templates and mode outlines.

## 1. Fact-First Repo Scan

1. Read existing `README.md`, manifests, `LICENSE`, `CONTRIBUTING.md`, scripts, and media folders first. Never invent features, links, or commands.
2. Unless media/links are already supplied, send one short intake message listing existing media found and confirming optional banner, preview video, and links. Omit absent slots cleanly with zero placeholders.

## 2. Design Policy

- **Header:** Project banner (`assets/banner.png`), dual-theme `<picture>` (`prefers-color-scheme: dark`), or text-first `# <Project>` + 1-2 sentence plain-English summary.
- **Designed flat action buttons (curated `<= 5`, NEVER bare `·` text links or badge walls):** Style top nav and contact links as curated flat `shields.io` buttons (`?style=flat&logo=...&logoColor=white`, up to 5 verified links). Use 1 primary brand/accent CTA plus charcoal/neutral secondaries (`#161616`, `#262626`, `#3F3F3C`, `#595854`), or brand colors for profile contact links (e.g. Gmail `#D14836`, Facebook `#1877F2`, Instagram `#E4405F`). Verify every Simple Icons `logo=` slug renders an icon (or omit `logo` when none applies). Never leave top nav/contact bars as plain `Label · Label` text links, and ban clutter badge walls (`> 5` badges, CI/coverage/star/fork/download/version counters, visitor counters, GitHub stats widgets).
- **Full-width quiet tables (ZERO shrink-wrapped pipe tables & ZERO Column 1 blue-link walls):** Render every README table as a full-width HTML `<table>` with `align="left"` and explicit pixel `<th width="...">` attributes summing to `1260` (e.g. 2 cols `260 + 1000`, 3 cols `240 + 360 + 660`, 4 cols `180 + 460 + 480 + 140`) so GitHub's `display: block; width: max-content; max-width: 100%` CSS expands the table to fill 100% width cleanly. Keep tables to 2-4 columns with concise 1-line cells (`<= 15` words/cell). Style Column 1 in neutral monospace (`<code>id</code>`) or bold (`<strong>Name</strong>`); place action links in the final column or a quiet folder link below.
- **Avoid keyword stuffing:** Write for human readers, not search scrapers. Lead with 1-2 natural sentences explaining what the project does and who it helps. Ban comma-stuffed SEO tag dumps, hype adjectives, and repetitive synonyms.
- **Sentence-case headings & clean folding:** Use uniform sentence case (`## Preview`, `## What <Project> does`, `## Install`, `## Guides`, `## License`). Fold long `Building from source`, `Development commands`, and script reference tables inside `<details><summary>...</summary>...</details>`.
- **Video-only `## Preview`:** Place the bare `https://github.com/user-attachments/assets/<uuid>` URL on its own line with zero duplicate static thumbnails. (Upload `< 10 MB` `yuv420p` `bt709` `+faststart` MP4 via a discarded classic GitHub `<file-attachment>` draft comment using the `browser` subagent, verify playback, and commit via PR.)

## 3. Layman-First Layering (3 Modes)

Match the repository using [references/readme-templates.md](references/readme-templates.md):
- **Mode A (App / Product):** Banner + curated flat action buttons (`<= 5`), optional callout, video-only `## Preview`, plain-English outcomes, fastest user install/try path, requirements, guides, folded build commands, full-width HTML `<table>`s, SPDX license.
- **Mode B (Library / CLI / Skill Pack):** Banner + curated flat action buttons (`<= 5`), 1-2 sentence summary, optional `## Built with ...` showcase (flagship video + folded clips), full-width HTML `<table>`s, install, folded scripts table, license.
- **Mode C (GitHub Profile):** Dual-theme `<picture>` banner and cards, flat brand-colored contact buttons, optional full-width HTML tables (do not force `## Selected work` unless requested).

## 4. Deterministic Verification Gate

```bash
python3 <sardine-readme-dir>/scripts/audit-readme.py <path/to/README.md>
python3 <sardine-prose-dir>/scripts/check-prose.py --readme <path/to/README.md>
```
Verify generated PNG banners (`1600x533`), OG cards (`1200x630`), and SVG banners via `sardine-cover`.

**Iron Gate:** Zero unstyled `·` text nav bars, zero badge walls (`> 5` or dynamic stat counters), zero Markdown pipe tables, zero narrow HTML tables (`<th width>` sum `< 960`), zero Column 1 blue-link walls, zero keyword stuffing, zero placeholders, zero broken links, zero mixed video+image previews, zero AI slop, and zero em dashes.
