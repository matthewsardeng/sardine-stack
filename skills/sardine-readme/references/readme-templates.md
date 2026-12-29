# Sardine README: Flat Action Buttons & Full-Width Table Templates

Load this reference when drafting or restructuring a `README.md` under `sardine-readme` v4.1.0.

## Reference Micro-Skeletons

### Banner + Curated Flat Action Buttons (`<= 5`)
```html
<p align="center">
  <img src="./assets/banner.png" width="100%" alt="<Project>: <plain-English summary>" />
</p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/Install-0B7A6E?style=flat&logo=gnubash&logoColor=white" alt="Install" /></a>
  <a href="#preview"><img src="https://img.shields.io/badge/Preview-161616?style=flat&logo=storybook&logoColor=white" alt="Preview" /></a>
  <a href="#guides"><img src="https://img.shields.io/badge/Guides-262626?style=flat&logo=readthedocs&logoColor=white" alt="Guides" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-595854?style=flat&logo=opensourceinitiative&logoColor=white" alt="License" /></a>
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

### Full-Width Quiet HTML Table (`<th width>` summing to `1260`)
GitHub renders README tables with `display: block; width: max-content; max-width: 100%`, which shrink-wraps Markdown pipe tables; explicit pixel `<th width="...">` attributes summing to `1260` expand the table cleanly to full width.

```html
<table>
  <thead>
    <tr>
      <th width="260" align="left">Item</th>
      <th width="1000" align="left">Role</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>core-item</code></td>
      <td>Short one-line summary written in plain English</td>
    </tr>
    <tr>
      <td><code>second-item</code></td>
      <td>Concise outcome with zero filler or jargon</td>
    </tr>
  </tbody>
</table>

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
1. Banner + curated flat action buttons (`<= 5` verified links).
2. Optional concise status callout (`> **...**`).
3. `## Preview` (video-only embed).
4. `## What <Project> does` (3-6 bold-lead plain-English bullets).
5. `## Download and install` (or `## How to try it`) with full-width HTML `<table>` when listing platforms.
6. `## Requirements` (plain-English runtime needs).
7. `## Guides` (short bullet list linking `docs/` files).
8. `<details><summary>Building from source</summary>...</details>`.
9. `## License` (SPDX identifier + `[LICENSE](./LICENSE)`).

### Mode B: Library / CLI / Skill Pack
1. Banner + curated flat action buttons (`<= 5`) + 1-2 sentence human-first summary.
2. Optional `## Built with <Project>` (flagship video + folded clips + compact full-width HTML showcase table).
3. Quiet 2-column full-width HTML capability/skill table (neutral monospace Column 1) + 1 quiet folder link.
4. `## Install` + folded manual copy steps if multi-target.
5. `<details><summary>Bundled scripts</summary>...</details>` (full-width HTML table, neutral monospace Column 1).
6. `## Requirements`, optional `## Customization`, `## License`.

### Mode C: GitHub Profile README (`<username>/<username>`)
1. Dual-theme `<picture>` banner via `sardine-cover`.
2. Flat brand-colored contact buttons (`Email`, socials, site; `<= 5`).
3. Focused visual `<picture>` cards or optional full-width HTML tables (~30-60 lines total, zero third-party stats widgets). Do not add `## Selected work` unless explicitly requested.
