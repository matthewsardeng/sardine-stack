# Sardine README: Pure Typographic Minimal Templates

Load this reference when drafting or restructuring a `README.md` under `sardine-readme` v4.0.0.

## Reference Micro-Skeletons

### Banner + Centered Typographic Nav Bar (Zero Badges)
```html
<p align="center">
  <img src="./assets/banner.png" width="100%" alt="<Project>: <plain-English summary>" />
</p>

<p align="center">
  <a href="#install">Install</a> &nbsp;&middot;&nbsp;
  <a href="#preview">Preview</a> &nbsp;&middot;&nbsp;
  <a href="#guides">Guides</a> &nbsp;&middot;&nbsp;
  <a href="./LICENSE">License</a>
</p>
```

### Dual-Theme `<picture>` Banner
```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
    <img src="./assets/banner-light.svg" width="100%" alt="<Project>: <plain-English summary>" />
  </picture>
</p>
```

### Quiet Cohesive Table (Zero Column 1 Blue-Link Wall)
```markdown
| Item | Role |
| :--- | :--- |
| `core-item` | Short one-line summary written in plain English |
| `second-item` | Concise outcome with zero filler or jargon |

Browse full definitions in [`folder/`](./folder).
```

### Video-Only Preview + Optional Folded Extra Clips
```markdown
## Preview

https://github.com/user-attachments/assets/<flagship-uuid>

<details>
<summary>More demos</summary>

**Project B**

https://github.com/user-attachments/assets/<second-uuid>

</details>
```

### Folded Build / Reference Section
```markdown
<details>
<summary>Building from source</summary>

\`\`\`bash
pnpm install
pnpm build
\`\`\`

</details>
```

## Adaptive Mode Outlines

Use uniform sentence-case headings and keep visible text concise (40-120 lines outside `<details>` blocks; 30-60 lines for Profile READMEs). Write naturally for humans and avoid keyword stuffing.

### Mode A: End-User App / Product
1. Banner + centered typographic nav bar (up to 5 verified links).
2. Optional concise status callout (`> **...**`).
3. `## Preview` (video-only embed).
4. `## What <Project> does` (3-6 bold-lead plain-English bullets).
5. `## Download and install` (or `## How to try it`).
6. `## Requirements` (plain-English runtime needs).
7. `## Guides` (short bullet list linking `docs/` files).
8. `<details><summary>Building from source</summary>...</details>`.
9. `## License` (SPDX identifier + `[LICENSE](./LICENSE)`).

### Mode B: Library / CLI / Skill Pack
1. Banner + centered typographic nav bar + 1-2 sentence human-first summary.
2. Optional `## Built with <Project>` (flagship video + folded clips + compact showcase table).
3. Quiet 2-column capability/skill table (neutral monospace Column 1) + 1 quiet folder link.
4. `## Install` + folded manual copy steps if multi-target.
5. `<details><summary>Bundled scripts</summary>...</details>` (quiet neutral monospace Column 1).
6. `## Requirements`, optional `## Customization`, `## License`.

### Mode C: GitHub Profile README (`<username>/<username>`)
1. Dual-theme `<picture>` banner via `sardine-cover`.
2. Centered typographic contact bar (`Email` &middot; socials &middot; site).
3. Compact `## Selected work` table (neutral bold Column 1, 1-line summary, short `Repo` link last).
4. Focused visual/card or short table sections (~30-60 lines total, zero third-party stats widgets).
