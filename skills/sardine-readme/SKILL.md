---
name: sardine-readme
description: "Create or polish formal, scannable, asset-aware README.md files combining header-first clarity with technical precision, zero AI slop, and zero em dashes."
license: MIT
metadata:
  version: "1.1.0"
---

# Sardine README

Author or polish concise, formal, scannable `README.md` files grounded in real repository state, with zero AI slop and zero em dashes.

**Prerequisite:** Follow `sardine-prose` for voice, anti-slop discipline, and the strict no-em-dash (`U+2014`) rule.

## 1. Repo Scan & Optional-Asset Intake

1. **Inspect the repo first:** Read any existing `README.md`, manifests (`package.json`, `Cargo.toml`, `pyproject.toml`), `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`, build/release scripts, and media folders (`docs/`, `assets/`, `public/`, `media/`). Never invent assets, links, install commands, or features.
2. **One concise intake prompt:** Unless the user already supplied all media and links in their prompt, ask once concisely to confirm optional visuals and links (listing any existing media found in the repo):
   - **Header visual:** Logo, full-width banner, or light/dark `<picture>` pair.
   - **Demo media:** Video URL, GIF, or 1-2 screenshots.
   - **Top link line:** Live site, docs, or releases URL.
   State explicitly that every visual asset is optional. Omit any absent slot cleanly rather than inserting placeholders or `TODO` markers.

## 2. Header, Media & Badge Policy

- **Banner or light/dark `<picture>` first (when present):** Render centered `<p align="center">` media at the top. Use `<picture>` with `<source media="(prefers-color-scheme: dark)" srcset="...">` when light/dark variants exist, or `<img src="..." width="100%" alt="...">` with accurate `alt` text.
- **Text-first header (when no banner exists):** Start with `# <Project Name>` (or centered logo plus title), followed by a 1-2 sentence value statement naming what the project does and who it serves.
- **Top link line (optional):** At most one centered text-link line (`[Docs](...) | [Releases](...) | [Demo](...)`) for verified destinations only.
- **Zero visual clutter:** No shields.io badge walls, no emoji headings, no decorative divider spam, and no invented metrics.

## 3. Adaptive Section Blueprint

Include only the sections warranted by what exists and matters for the repository type (end-user app, CLI/tool, library/SDK, or skill/plugin pack). Omit unused sections cleanly:

1. **Header:** Banner/logo (if present), title, 1-2 sentence summary, and optional link line.
2. **Demo:** Embedded video, GIF, or 1-2 real screenshots (only if demo media exists).
3. **What `<Project>` Does** (or **Capabilities** / **Skills**): 3-6 concise bullets with bold lead-ins (`- **<Capability>:** <what it does and why it matters>`) or a compact summary table grounded in real code. Keep each row plain, verb-first, and under ~15 words with zero jargon stacks.
4. **Install** / **Download & Install**: Fastest verified path for the primary user (binary release steps with checksum note, package manager command, or clone/copy instructions).
5. **Quick Start** / **Usage**: 1-3 concrete, runnable examples showing the primary flow. Wrap reference tables or example catalogs exceeding ~8 rows in `<details><summary>...</summary>...</details>`.
6. **Requirements:** Non-obvious OS, runtime, hardware, or optional dependency constraints (omit if none).
7. **Guides & Docs:** Short bullet list linking to `docs/` files (`USER_GUIDE.md`, `ARCHITECTURE.md`, `TROUBLESHOOTING.md`, `CHANGELOG.md`, `CONTRIBUTING.md`) so deep manuals stay out of `README.md`.
8. **Building from Source** / **Development**: Exact verified build and test commands when contributor setup differs from end-user install.
9. **License:** Exact SPDX license identifier and relative link to the repo's `LICENSE` file.

## 4. Verification Gate

Before finishing a `README.md`:
- Verify every relative file path, image path, anchor link, and CLI command against the actual repository.
- Check scannability: keep `README.md` concise (typically 40-150 lines outside `<details>` blocks) and move deep reference docs to `docs/`.
- Confirm zero `U+2014` em dashes and zero AI-slop filler.

**Iron Gate:** Never leave placeholder media, broken relative links, badge walls, unverified install commands, AI slop, or em dashes in a README.
