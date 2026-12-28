---
name: sardine-readme
description: "Layman-first, scannable README.md files and bespoke banners for apps, libraries, and profiles with flat action buttons and video embeds."
license: MIT
metadata:
  version: "2.4.0"
---

# Sardine README

Author or polish concise, scannable, layman-first `README.md` files grounded in real repository state, with curated flat action buttons, default Luminous Mist Diagonal README banners (`1600x533`) and website embed previews (`1200x630`), saved Dark Tactile Studio alternative, clean video embeds, zero AI slop, and zero em dashes.

**Prerequisites:**
- Follow `sardine-prose` (using the **User-Facing Layman Register** for top user-facing sections and **Engineering Spec Register** for local dev/build commands, with zero `U+2014` em dashes).
- Read [references/banner-craft.md](references/banner-craft.md) whenever creating or upgrading a README header banner or website embed preview (both defaults can be overridden if the user requests another style).

## 1. Repo Scan & Optional-Asset Intake

1. **Inspect the repo first:** Read any existing `README.md`, manifests (`package.json`, `Cargo.toml`, `pyproject.toml`), `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`, build/release scripts, and media folders (`docs/`, `assets/`, `public/`, `media/`). Never invent assets, links, install commands, or features.
2. **One concise intake prompt:** Unless the user already supplied all media and links, ask once concisely to confirm optional visuals and links (listing any existing media found in the repo):
   - **Header visual:** Static/animated SVG banner or light/dark `<picture>` pair.
   - **Demo media:** GitHub-hosted MP4 video URL, GIF, or 1-2 screenshots.
   - **Action links:** Live site, user guide, setup guide, releases, or profile contact links.
   State explicitly that every visual asset is optional. Omit any absent slot cleanly rather than inserting placeholders or `TODO` markers.

## 2. Header, Action Buttons & Media Policy

- **Banner or light/dark `<picture>` first (when present):** Render centered `<p align="center">` media at the top. Default project README banners (`1600x533`) and website embed previews (`1200x630`) both use Luminous Mist Diagonal PNG (`<img src="<banner-path>" width="100%" alt="...">`), with Dark Tactile Studio saved as an alternative and both overridable on request. Use `<picture>` with `<source media="(prefers-color-scheme: dark)" srcset="...">` when light/dark SVG variants exist (such as Profile READMEs).
- **Text-first header (when no banner exists):** Start with `# <Project Name>` (or centered logo plus title), followed by a 1-2 sentence plain-English summary naming what the project does and who it helps.
- **Curated flat action buttons (preferred for top navigation):** Render a single centered row of **up to 5 purposeful flat `shields.io` action buttons** (`?style=flat&logo=...&logoColor=white`) linking to verified high-value destinations (for example: live app CTA, User Guide, Optional Cloud Setup, Third-Party Notices, or Profile contact links). Never pad low-value or redundant links (such as a `LICENSE` button when `## License` exists) just to fill a row. Use the project's primary accent color for the lead CTA and clean charcoal/neutral tones for secondary buttons.
- **Strict anti-clutter policy:** Ban noisy status/CI/coverage/stars/version/visitor-counter badge walls, GitHub stats card widgets, emoji headings, decorative divider spam, and invented metrics.
- **Video-only Preview / Demo embeds:** When a demo video is uploaded to GitHub (`https://github.com/user-attachments/assets/...`), place the bare asset URL on its own line under `## Preview` or `## Demo` with **zero redundant static thumbnail or image preview** above or beside it. When asked to upload a demo MP4 for a README embed, encode it under 10 MB (`yuv420p`, `bt709`, `+faststart`), stage it in `browser_sandbox/uploads/`, delegate to the `browser` subagent to upload into a discarded GitHub draft markdown field (such as `/issues/new`, never submitted) to capture the `user-attachments` URL, and commit that URL into `README.md` via PR.

### Reference Micro-Skeletons (Adapt to Active Repo)

Light/dark `<picture>` banner:
```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
    <img src="./assets/banner-light.svg" width="100%" alt="<Project>: <plain-English summary>" />
  </picture>
</p>
```

Curated flat action buttons (up to 5 verified links, 1 primary brand accent + neutral/dark secondaries):
```html
<p align="center">
  <a href="<live-url>"><img src="https://img.shields.io/badge/Try%20App-<ACCENT_HEX>?style=flat&logo=vercel&logoColor=white" alt="Try App" /></a>
  <a href="./docs/USER_GUIDE.md"><img src="https://img.shields.io/badge/User%20Guide-161616?style=flat&logo=readthedocs&logoColor=white" alt="User Guide" /></a>
  <a href="./NOTICE.md"><img src="https://img.shields.io/badge/Third--Party%20Notices-595854?style=flat&logo=opensourceinitiative&logoColor=white" alt="Third-Party Notices" /></a>
</p>
```

Video-only preview embed:
```markdown
## Preview

https://github.com/user-attachments/assets/<asset-uuid>
```

## 3. Layman-First Copy Layering & 3 Adaptive Modes

**Layman-First Rule:** Write the top half of every README in straightforward, everyday English so a first-time non-technical visitor grasps what the project does and how to try it within 10 seconds. Tuck developer setup, build commands, verification suites, and deep references cleanly into the bottom sections, and move long manuals into `docs/`.

Choose the mode that matches the repository and omit unused sections cleanly:

### Mode A: End-User App / Product
Use sentence-case section headings matching `sardine-prose`:
1. **Header:** Banner (if present) + centered row of up to 5 flat action buttons.
2. **Optional concept / status callout:** One concise blockquote (`> **...**`) if users need an upfront prototype, safety, or scope notice.
3. **Preview / Demo:** Video-only GitHub embed (or 1-2 real screenshots if no video exists).
4. **What `<Project>` does:** 3-6 plain-English bullets with bold lead-ins (`- **<Outcome>:** <straightforward explanation>`), zero jargon stacks.
5. **How to try it** / **Download and install**: Fastest verified path for an everyday user (live link steps or release installer with checksum note).
6. **Requirements:** Plain-English OS, browser, or hardware requirements (omit if none).
7. **Guides and docs:** Short bullet list linking to `docs/` files (`USER_GUIDE.md`, `TROUBLESHOOTING.md`, `ARCHITECTURE.md`, `NOTICE.md`).
8. **Running locally** / **Building from source**: Exact verified developer commands tucked near the bottom.
9. **License:** Exact SPDX identifier and relative link to `LICENSE`.

### Mode B: Library / CLI / Skill Pack
1. **Header:** Banner/title + 1-2 sentence plain-English summary + optional flat action buttons.
2. **Capabilities / Skills:** Compact plain-English table or 3-6 verb-first bullets grounded in real code (under ~15 words per row).
3. **Install:** Fastest verified package manager or clone/copy command.
4. **Quick start / Usage:** 1-3 concrete runnable examples; wrap reference tables exceeding ~8 rows in `<details><summary>...</summary>...</details>`.
5. **Requirements and customization:** Non-obvious runtime/optional dependencies and clean override guidance.
6. **License:** Exact SPDX identifier and relative link to `LICENSE`.

### Mode C: GitHub Profile README (`<username>/<username>`)
1. **Header:** Light/dark `<picture>` banner (warm/neutral light + cool GitHub `#0d1117` dark) via [references/banner-craft.md](references/banner-craft.md).
2. **Personal Bio:** 2-3 authentic, straightforward sentences grounding background, focus, and craft.
3. **Contact Buttons:** Single row of flat `shields.io` contact links (`Email`, socials, site) matching verified destinations only.
4. **Compact Scannable Tables:** Short high-substance sections (e.g., `## Focus`, `## Recognition & credentials`, `## Roles & stack`). Keep the entire profile README concise (~30-60 lines) with zero third-party GitHub stats widget clutter.

## 4. Verification Gate

Before finishing a `README.md` (resolve `<skill-dir>` from each skill's installed directory):
- Run `python3 <sardine-prose-dir>/scripts/check-prose.py --readme <path/to/README.md>` (verifies zero `U+2014` em dashes, zero AI-slop filler, and zero broken relative links/assets).
- If a PNG banner or OG preview was created or edited, verify exact dimensions (`1600x533` / `1200x630`) and visually inspect every PNG via `read_file`. If an SVG banner was created or edited, run `node <sardine-readme-dir>/scripts/render-banner.mjs <banner.svg> [banner-dark.svg] --out /tmp/banner-verify` ([scripts/render-banner.mjs](scripts/render-banner.mjs)) and inspect generated light, cool dark (`#0d1117`), and reduced-motion PNGs via `read_file`.
- Check scannability: layman-first copy up top, dev details at bottom, typically 40-150 lines outside `<details>` blocks (30-60 lines for Profile READMEs), zero badge walls, and zero duplicate video+image previews.

**Iron Gate:** Never leave placeholder media, broken relative links, clutter badge walls, duplicate video+image previews, unverified install commands, AI slop, or em dashes in a README.
