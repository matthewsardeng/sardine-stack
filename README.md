<p align="center">
  <img src="./assets/banner.png" width="100%" alt="sardine-stack: modular skills for coding agents" />
</p>

<p align="center">
  <a href="#built-with-sardine-stack">Showcases</a> &nbsp;&middot;&nbsp;
  <a href="#skills">Skills</a> &nbsp;&middot;&nbsp;
  <a href="#install">Install</a> &nbsp;&middot;&nbsp;
  <a href="./LICENSE">MIT License</a>
</p>

Lean, modular skills for coding agents that keep diffs focused, interfaces clean, and changes verified against real builds. Designed for Claude Code, Codex, Cursor, and Antigravity with zero framework lock-in.

## Preview

https://github.com/user-attachments/assets/21c9ce96-d9f4-4992-bb82-baf16df0b6f4

## Built with sardine-stack

https://github.com/user-attachments/assets/8a6d48f2-ecab-44da-9011-0b02543ace59

<details>
<summary>More demos: Lineproof and Obelus</summary>

**Lineproof** (internet lag monitor and tamper-evident ISP proof dossier)

https://github.com/user-attachments/assets/d2ecee1a-50bd-4536-8fa2-24947ab15aa0

**Obelus** (offline edit spotter for PDFs, Word files, images, and scans)

https://github.com/user-attachments/assets/3024b41d-169d-42e8-833b-77e1b80652c4

</details>

| Project | What it is | Skills used | Repo |
| :--- | :--- | :--- | :--- |
| **Pebblicons** | 1,150+ rounded icons in six matched styles | `sardine-design`, `sardine-motion`, `sardine-cover` | [View](https://github.com/matthewsardeng/pebblicons) |
| **Lineproof** | Private internet lag monitor and ISP proof exporter | `sardine-launch`, `sardine-design`, `sardine-verify` | [View](https://github.com/matthewsardeng/Lineproof) |
| **Obelus** | Offline diff tool for PDFs, Word files, and scans | `sardine-launch`, `sardine-design`, `sardine-review` | [View](https://github.com/matthewsardeng/Obelus) |
| **Mimicube** | 3D Minecraft-skin VTuber stage and pose studio | `sardine-launch`, `sardine-design`, `sardine-motion` | [View](https://github.com/matthewsardeng/Mimicube) |
| **Acuta** | Cross-platform screen recorder with sharp click zoom | `sardine-motion`, `sardine-verify`, `sardine-readme` | [View](https://github.com/matthewsardeng/Acuta) |

## Skills

| Skill | What it does |
| :--- | :--- |
| `sardine-mode` | Core workflow, vertical-slice TDD, formal comments, and routing |
| `sardine-design` | Solid `#FFFFFF`/`#0A0A0A` high-contrast UI and A4 print baseline |
| `sardine-motion` | 60 fps Cream Studio + Obelus Hybrid demos and upbeat Foley QA |
| `sardine-icon` | 3-version app icon and logo trio with visual selection gate |
| `sardine-cover` | Luminous Mist README banners, OG cards, and profile SVGs |
| `sardine-verify` | Real-artifact checks across UI, APIs, binaries, and media |
| `sardine-review` | Tight-repro debugging, two-axis PR review, and deslop |
| `sardine-prose` | Direct technical writing with zero AI filler or em dashes |
| `sardine-readme` | Minimal typographic READMEs with deterministic audits |
| `sardine-github` | Safe branches, atomic commits, PRs, and repo metadata |
| `sardine-launch` | Idea grill, storyboard gate, and milestone loop bootstrap |
| `sardine-catchup` | Explicit-only recovery across chats, notes, and open PRs |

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

| Script | Purpose |
| :--- | :--- |
| `audit-readme.py` | Checks badges, link walls, stuffing, links, and em dashes |
| `check-prose.py` | Scans prose and source comments for filler and em dashes |
| `preflight-diff.py` | Flags debug markers, secrets, `.env` files, and AI trailers |
| `render-banner.mjs` | Checks SVG CSP safety and renders light/dark banner PNGs |
| `trio-sheet.py` | Renders isolated 3-version icon sheets at 192, 64, and 16 px |
| `scan-unsettled.py` | Summarizes open notes, dirty repos, PRs, and recent chats |
| `init-roadmap.py` | Generates `state.json`, loop prompt, state note, and cards |
| `validate-roadmap.py` | Validates roadmap schemas, dependencies, and track ownership |

</details>

## Requirements

- Core workflow, writing, design tokens, review, and GitHub skills need zero extra tools.
- Optional headless Chromium or Playwright (`playwright-cli`) for visual and PDF checks.
- Optional `ffmpeg`, `hyperframes`, and `earshot` for 60 fps demos and audio mastering.

## Customization

Keep workspace rules and personal preferences in your `AGENTS.md` or `CLAUDE.md` so upstream updates stay clean.

## License

[MIT](./LICENSE)
