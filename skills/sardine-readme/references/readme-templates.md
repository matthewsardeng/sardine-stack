# Sardine README: Micro-Skeletons & Adaptive Mode Outlines

Load this reference when drafting or restructuring a `README.md`.

## Reference Micro-Skeletons

Light/dark `<picture>` banner (for dual-theme SVG banners or Profile READMEs):
```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
    <img src="./assets/banner-light.svg" width="100%" alt="<Project>: <plain-English summary>" />
  </picture>
</p>
```

Curated flat action buttons (up to 5 verified links: 1 primary accent lead CTA + neutral/dark secondaries):
```html
<p align="center">
  <a href="<live-url>"><img src="https://img.shields.io/badge/Try%20App-<ACCENT_HEX>?style=flat&logo=vercel&logoColor=white" alt="Try App" /></a>
  <a href="./docs/USER_GUIDE.md"><img src="https://img.shields.io/badge/User%20Guide-161616?style=flat&logo=readthedocs&logoColor=white" alt="User Guide" /></a>
  <a href="./NOTICE.md"><img src="https://img.shields.io/badge/Third--Party%20Notices-595854?style=flat&logo=opensourceinitiative&logoColor=white" alt="Third-Party Notices" /></a>
</p>
```

Video-only preview embed (bare URL on its own line, zero redundant static thumbnails):
```markdown
## Preview

https://github.com/user-attachments/assets/<asset-uuid>
```

## Adaptive Mode Outlines

Omit unused sections cleanly; keep every README scannable (typically 40-150 lines outside `<details>` blocks, 30-60 lines for Profile READMEs).

### Mode A: End-User App / Product
1. **Header:** Banner (if present) + centered row of up to 5 flat action buttons.
2. **Optional status callout:** One concise blockquote (`> **...**`) for prototype/safety/scope notices.
3. **Preview / Demo:** Video-only GitHub embed (or 1-2 real screenshots if no video exists).
4. **What `<Project>` does:** 3-6 plain-English bullets (`- **<Outcome>:** <straightforward explanation>`), zero jargon stacks.
5. **How to try it / Download and install:** Fastest verified user path (live link steps or release installer with checksum note).
6. **Requirements:** Plain-English OS, browser, or hardware requirements (omit if none).
7. **Guides and docs:** Short list linking to `docs/` files.
8. **Running locally / Building from source:** Exact verified developer commands tucked near the bottom.
9. **License:** Exact SPDX identifier and relative link to `LICENSE`.

### Mode B: Library / CLI / Skill Pack
1. **Header:** Banner/title + 1-2 sentence plain-English summary + optional flat action buttons.
2. **Capabilities / Skills:** Compact plain-English table or 3-6 verb-first bullets grounded in real code (under ~15 words per row).
3. **Install:** Fastest verified package manager or clone/copy command.
4. **Quick start / Usage:** 1-3 concrete runnable examples; wrap reference tables over ~8 rows in `<details><summary>...</summary>...</details>`.
5. **Requirements and customization:** Non-obvious runtime/optional dependencies and override guidance.
6. **License:** Exact SPDX identifier and relative link to `LICENSE`.

### Mode C: GitHub Profile README (`<username>/<username>`)
1. **Header:** Light/dark `<picture>` banner (warm/neutral light + cool GitHub `#0d1117` dark) via [banner-craft.md](banner-craft.md).
2. **Personal Bio:** 2-3 authentic, straightforward sentences grounding background, focus, and craft.
3. **Contact Buttons:** Single row of flat `shields.io` contact links matching verified destinations only.
4. **Compact Scannable Tables:** Short high-substance sections (for example, `## Focus`, `## Recognition & credentials`, `## Roles & stack`), ~30-60 lines total, zero third-party stats widget clutter.
