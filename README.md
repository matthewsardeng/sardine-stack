<p align="center">
  <img src="./assets/banner.png" width="100%" alt="sardine-stack: modular skills for coding agents" />
</p>

<p align="center">
  <a href="#built-with-sardine-stack"><img src="https://img.shields.io/badge/Showcases-0B7A6E?style=flat&logo=storybook&logoColor=white" alt="Showcases" /></a>
  <a href="#skills"><img src="https://img.shields.io/badge/Skills-161616?style=flat&logo=buffer&logoColor=white" alt="Skills" /></a>
  <a href="#install"><img src="https://img.shields.io/badge/Install-262626?style=flat&logo=gnubash&logoColor=white" alt="Install" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/MIT%20License-595854?style=flat&logo=opensourceinitiative&logoColor=white" alt="MIT License" /></a>
</p>

Lean, modular skills for coding agents that keep diffs focused, interfaces clean, and changes verified against real builds. Designed for Claude Code, Codex, Cursor, and Antigravity with zero framework lock-in.

## Preview

https://github.com/user-attachments/assets/85f1061e-9cd2-4ac5-8a61-32b7bdaec2fe

## Built with sardine-stack

https://github.com/user-attachments/assets/3635a05b-5c2a-45d5-9b0e-1309ad67bdf5

<details>
<summary>More demos: Lineproof and Obelus</summary>

**Lineproof** (internet lag monitor and tamper-evident ISP proof dossier)

https://github.com/user-attachments/assets/d2ecee1a-50bd-4536-8fa2-24947ab15aa0

**Obelus** (offline edit spotter for PDFs, Word files, images, and scans)

https://github.com/user-attachments/assets/3024b41d-169d-42e8-833b-77e1b80652c4

</details>

<table>
  <thead>
    <tr>
      <th width="160" align="left">Project</th>
      <th width="460" align="left">What it is</th>
      <th width="520" align="left">Skills used</th>
      <th width="120" align="left">Repo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Pebblicons</strong></td>
      <td>1,150+ rounded icons in six matched styles</td>
      <td><code>sardine-design</code>, <code>sardine-motion</code>, <code>sardine-cover</code></td>
      <td><a href="https://github.com/matthewsardeng/pebblicons">View</a></td>
    </tr>
    <tr>
      <td><strong>Obelus</strong></td>
      <td>Offline diff tool for PDFs, Word files, and scans</td>
      <td><code>sardine-launch</code>, <code>sardine-design</code>, <code>sardine-review</code></td>
      <td><a href="https://github.com/matthewsardeng/Obelus">View</a></td>
    </tr>
    <tr>
      <td><strong>Mimicube</strong></td>
      <td>3D Minecraft-skin VTuber stage and pose studio</td>
      <td><code>sardine-launch</code>, <code>sardine-design</code>, <code>sardine-motion</code></td>
      <td><a href="https://github.com/matthewsardeng/Mimicube">View</a></td>
    </tr>
    <tr>
      <td><strong>Acuta</strong></td>
      <td>Cross-platform screen recorder with sharp click zoom</td>
      <td><code>sardine-motion</code>, <code>sardine-verify</code>, <code>sardine-readme</code></td>
      <td><a href="https://github.com/matthewsardeng/Acuta">View</a></td>
    </tr>
  </tbody>
</table>

## Skills

<table>
  <thead>
    <tr>
      <th width="260" align="left">Skill</th>
      <th width="1000" align="left">What it does</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>sardine-mode</code></td>
      <td>Core workflow, vertical-slice TDD, formal comments, and routing</td>
    </tr>
    <tr>
      <td><code>sardine-design</code></td>
      <td>Solid <code>#FFFFFF</code>/<code>#0A0A0A</code> high-contrast UI and A4 print baseline</td>
    </tr>
    <tr>
      <td><code>sardine-motion</code></td>
      <td>60 fps bespoke Cream Studio demos with upbeat Foley QA</td>
    </tr>
    <tr>
      <td><code>sardine-icon</code></td>
      <td>3-version app icon and logo trio with visual selection gate</td>
    </tr>
    <tr>
      <td><code>sardine-cover</code></td>
      <td>Luminous Mist README banners, OG cards, and profile SVGs</td>
    </tr>
    <tr>
      <td><code>sardine-verify</code></td>
      <td>Real-artifact checks across UI, APIs, binaries, and media</td>
    </tr>
    <tr>
      <td><code>sardine-review</code></td>
      <td>Tight-repro debugging, two-axis PR review, and deslop</td>
    </tr>
    <tr>
      <td><code>sardine-prose</code></td>
      <td>Direct technical writing with zero AI filler or em dashes</td>
    </tr>
    <tr>
      <td><code>sardine-readme</code></td>
      <td>Layman-first READMEs with flat action buttons and full-width tables</td>
    </tr>
    <tr>
      <td><code>sardine-github</code></td>
      <td>Safe branches, atomic commits, PRs, and repo metadata</td>
    </tr>
    <tr>
      <td><code>sardine-launch</code></td>
      <td>Idea grill, storyboard gate, and milestone loop bootstrap</td>
    </tr>
    <tr>
      <td><code>sardine-catchup</code></td>
      <td>Explicit-only recovery across chats, notes, and open PRs</td>
    </tr>
  </tbody>
</table>

All skill definitions live inside [`skills/`](./skills).

## Install

```bash
npx skills add matthewsardeng/sardine-stack
```

<details>
<summary>Manual clone and copy</summary>

```bash
git clone https://github.com/matthewsardeng/sardine-stack
cp -R sardine-stack/skills/* ~/.agents/skills/   # Antigravity
cp -R sardine-stack/skills/* ~/.claude/skills/   # Claude Code
cp -R sardine-stack/skills/* ~/.codex/skills/    # Codex
cp -R sardine-stack/skills/* .cursor/skills/     # Cursor
```

</details>

<details>
<summary>Bundled zero-dependency scripts (8)</summary>

<table>
  <thead>
    <tr>
      <th width="280" align="left">Script</th>
      <th width="980" align="left">Purpose</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>audit-readme.py</code></td>
      <td>Checks action buttons, full-width tables, stuffing, links, and em dashes</td>
    </tr>
    <tr>
      <td><code>check-prose.py</code></td>
      <td>Scans prose and source comments for filler and em dashes</td>
    </tr>
    <tr>
      <td><code>preflight-diff.py</code></td>
      <td>Flags debug markers, secrets, <code>.env</code> files, and AI trailers</td>
    </tr>
    <tr>
      <td><code>render-banner.mjs</code></td>
      <td>Checks SVG CSP safety and renders light/dark banner PNGs</td>
    </tr>
    <tr>
      <td><code>trio-sheet.py</code></td>
      <td>Renders isolated 3-version icon sheets at 192, 64, and 16 px</td>
    </tr>
    <tr>
      <td><code>scan-unsettled.py</code></td>
      <td>Summarizes open notes, dirty repos, PRs, and recent chats</td>
    </tr>
    <tr>
      <td><code>init-roadmap.py</code></td>
      <td>Generates <code>state.json</code>, loop prompt, state note, and cards</td>
    </tr>
    <tr>
      <td><code>validate-roadmap.py</code></td>
      <td>Validates roadmap schemas, dependencies, and track ownership</td>
    </tr>
  </tbody>
</table>

</details>

## Requirements

- Core workflow, writing, design tokens, review, and GitHub skills need zero extra tools.
- Optional headless Chromium or Playwright (`playwright-cli`) for visual and PDF checks.
- Optional `ffmpeg`, `hyperframes`, and `earshot` for 60 fps demos and audio mastering.

## Customization

Keep workspace rules and personal preferences in your `AGENTS.md` or `CLAUDE.md` so upstream updates stay clean.

## License

[MIT](./LICENSE)
