<p align="center">
  <img src="./assets/banner.png" width="100%" alt="sardine-stack: modular engineering, design, motion, and verification skills for coding agents." />
</p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/Quick%20Install-0B7A6E?style=flat&logo=terminal&logoColor=white" alt="Quick Install" /></a>
  <a href="#skills"><img src="https://img.shields.io/badge/Skills-161616?style=flat&logo=buffer&logoColor=white" alt="Skills" /></a>
  <a href="#bundled-scripts-zero-dependencies"><img src="https://img.shields.io/badge/Bundled%20Scripts-595854?style=flat&logo=python&logoColor=white" alt="Bundled Scripts" /></a>
</p>

Lean, portable agent skills for **Claude Code**, **Codex**, **Cursor**, and **Antigravity**. Covers vertical-slice TDD workflow, high-contrast UI design, 60 fps motion graphics, 3-version app icons and logos, real-artifact QA, code review, technical writing, and GitHub PR discipline with zero framework lock-in.

## Skills

| Skill | Trigger | What it does |
| :--- | :--- | :--- |
| [sardine-mode](skills/sardine-mode/SKILL.md) | Automatic (core workflow) | Default engineering workflow: keeps app diffs small (with a creative-craft exemption), tests behavior first, blocks shortcuts, optimizes context without model hardcoding, and routes to specialist skills. |
| [sardine-design](skills/sardine-design/SKILL.md) | UI, CSS, or PDF work | Solid `#FFFFFF`/`#0A0A0A` high-contrast UI, unboxed hairlines, A4 print/PDF, and lean anti-slop craft/QA. |
| [sardine-motion](skills/sardine-motion/SKILL.md) | Videos, banners, animations, or decks | Cream Studio + Sardine Motion (`cream-sardine-parked`): 60 fps HyperFrames demos (DOM + SVG + core GSAP), static Liquid Glass, blocky creamy Foley + drop-aligned music, SVG banners, HTML decks, and FFmpeg QA. |
| [sardine-icon](skills/sardine-icon/SKILL.md) | App icons, logos, or favicons | Always builds a 3-version trio (`App-Icon Craft`, `Logo-Design Vector`, `Sardine Hybrid`), renders a side-by-side proof sheet, and waits for selection before export. |
| [sardine-catchup](skills/sardine-catchup/SKILL.md) | Explicit `catch up` / `/sardine-catchup` | Read-only recovery across recent chats, open notes, roadmaps, dirty branches, and open PRs in one 15-second ELI5 brief. |
| [sardine-verify](skills/sardine-verify/SKILL.md) | Tests or proving a change | Proves changes work against the real built app, API, binary, banner, or video before claiming done. |
| [sardine-review](skills/sardine-review/SKILL.md) | Debugging or PR review | Debugs hard bugs from a tight repro, reviews diffs for spec and security issues, and strips AI slop. |
| [sardine-prose](skills/sardine-prose/SKILL.md) | Docs, RFCs, or prose cleanup | Keeps docs, RFCs, and copy clear, factual, audience-appropriate, and free of AI filler or em dashes. |
| [sardine-cover](skills/sardine-cover/SKILL.md) | README banners or OG previews | Builds high-contrast Luminous Mist Diagonal README banners (`1600x533`), website OG/embed preview cards (`1200x630`), and dual-theme profile SVGs with deterministic checks. |
| [sardine-readme](skills/sardine-readme/SKILL.md) | Creating or polishing a README | Writes or polishes layman-first `README.md` files with flat action buttons and video-only embeds; delegates banners and OG previews to `sardine-cover`. |
| [sardine-github](skills/sardine-github/SKILL.md) | Git commits, PRs, or GitHub actions | Manages branches, commits, PRs, issues, releases, and repo metadata safely with zero AI slop. |
| [sardine-launch](skills/sardine-launch/SKILL.md) | Starting a new project or roadmap | Guides idea intake, visual storyboard approval, private repo bootstrap, `state.json`, Milestone Cards, and a repeatable Loop Prompt with Draft PR gates. |

Skill dependencies:

- `sardine-mode` routes into all 11 specialist skills.
- `sardine-design` hands off to `sardine-verify`.
- `sardine-motion` hands off media and deck checks to `sardine-verify` and inherits `sardine-design` tokens for HTML decks.
- `sardine-icon` combines app-icon layering craft, geometric logo design, and `sardine-design` high-contrast discipline.
- `sardine-catchup` runs on explicit user request only and performs read-only recovery across chats, notes, roadmaps, and git/PRs.
- `sardine-review` references `sardine-verify`, `sardine-prose`, and `sardine-github` in its pre-commit gate.
- `sardine-cover` pairs with `sardine-readme` and `sardine-verify` for README hero banners, website OG/embed previews, and profile SVGs.
- `sardine-readme` builds on `sardine-prose` and delegates banner and OG/embed preview design to `sardine-cover`.
- `sardine-github` builds on `sardine-prose` and `sardine-review`.
- `sardine-launch` integrates `sardine-mode`, `sardine-design`, `sardine-verify`, `sardine-review`, `sardine-prose`, and `sardine-github`.

## Bundled Scripts (Zero Dependencies)

| Script | Purpose |
| :--- | :--- |
| [check-prose.py](skills/sardine-prose/scripts/check-prose.py) | Scans Markdown/text (`--readme`) and source comments (`--code`) for `U+2014` em dashes, AI-slop filler, and broken relative links. |
| [preflight-diff.py](skills/sardine-review/scripts/preflight-diff.py) | Scans git diffs and commits for `[DEBUG-*]` probes, secret leaks, `.env` files, AI `Co-Authored-By` trailers, and doc em dashes. |
| [render-banner.mjs](skills/sardine-cover/scripts/render-banner.mjs) | Audits README SVG banners for GitHub CSP safety and renders light, dark (`#0d1117`), and reduced-motion PNGs. |
| [audit-readme.py](skills/sardine-readme/scripts/audit-readme.py) | Audits `README.md` for em dashes, AI-slop filler, broken links, badge walls (`> 5`), mixed video+image previews, and leftover placeholders. |
| [trio-sheet.py](skills/sardine-icon/scripts/trio-sheet.py) | Renders a 3-version side-by-side icon comparison board (`192px`, `64px`, `16px` light/dark) with SVG hygiene stats. |
| [scan-unsettled.py](skills/sardine-catchup/scripts/scan-unsettled.py) | Scans open notes, dirty/unpushed repos, `state.json` milestones, optional open PRs, and the last 8 chat summaries. |
| [init-roadmap.py](skills/sardine-launch/scripts/init-roadmap.py) | Bootstraps `state.json`, `LOOP_PROMPT.md`, `.antigravity/state.md`, and milestone cards from JSON spec, then runs `validate-roadmap.py`. |
| [validate-roadmap.py](skills/sardine-launch/scripts/validate-roadmap.py) | Validates `docs/roadmap/state.json`, dependency graphs, disjoint parallel `files_owned` boundaries, and referenced milestone cards. |

## Install

```bash
npx skills add matthewsardeng/sardine-stack
```

Or clone and copy directly:

```bash
git clone https://github.com/matthewsardeng/sardine-stack
cp -R sardine-stack/skills/* ~/.agents/skills/   # Antigravity
cp -R sardine-stack/skills/* ~/.claude/skills/   # Claude Code
cp -R sardine-stack/skills/* ~/.codex/skills/    # Codex
cp -R sardine-stack/skills/* .cursor/skills/     # Cursor
```

## Requirements

- None for the core workflow, writing standards, GitHub discipline, design tokens, or code review.
- Optional headless Chromium/Brave or Playwright (`playwright-cli`) for visual screenshots and A4 PDF proof in `sardine-verify` and `sardine-design`.
- Optional `ffmpeg` (plus external tools such as `hyperframes` and `earshot` when installed) for 60 fps video rendering and audio QA in `sardine-motion`.
- Optional subagent delegation in your harness for `sardine-mode` context isolation and fresh-eyes review.

## Customization

Keep personal settings (workspace rules, temporary preferences, or project overrides) in your `AGENTS.md` or `CLAUDE.md` so upstream skill updates remain clean.

## License

[MIT](LICENSE)
