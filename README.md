<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
    <img src="./assets/banner-light.svg" width="100%" alt="sardine-stack: modular engineering, design, motion, and verification skills for coding agents." />
  </picture>
</p>

Portable agent skills for software engineering, UI design, motion graphics, verification, code review, technical writing, and GitHub workflows. Works in Antigravity, Claude Code, Codex, and Cursor, using optional browser, media, or subagent tools when available and falling back cleanly when they are not.

## Skills

| Skill | Trigger | What it does |
| :--- | :--- | :--- |
| [sardine-mode](skills/sardine-mode/SKILL.md) | Automatic (core workflow) | Default engineering workflow: keeps app diffs small (with a creative-craft exemption), tests behavior first, blocks shortcuts, optimizes context without model hardcoding, and routes to specialist skills. |
| [sardine-design](skills/sardine-design/SKILL.md) | UI, CSS, or PDF work | Designs clean, accessible web UIs and printable A4 PDFs with zero visual clutter. |
| [sardine-motion](skills/sardine-motion/SKILL.md) | Videos, banners, animations, or decks | Builds 60 fps HyperFrames product demos (pure DOM + SVG + core GSAP), animated README banners, SVG motion, and HTML decks with continuous audio and FFmpeg mastering. |
| [sardine-verify](skills/sardine-verify/SKILL.md) | Tests or proving a change | Proves changes work against the real built app, API, binary, banner, or video before claiming done. |
| [sardine-review](skills/sardine-review/SKILL.md) | Debugging or PR review | Debugs hard bugs from a tight repro, reviews diffs for spec and security issues, and strips AI slop. |
| [sardine-prose](skills/sardine-prose/SKILL.md) | Docs, RFCs, or prose cleanup | Keeps docs, RFCs, and copy clear, factual, audience-appropriate, and free of AI filler or em dashes. |
| [sardine-readme](skills/sardine-readme/SKILL.md) | Creating or polishing a README | Writes or polishes layman-first `README.md` files and bespoke banners for apps, libraries, and GitHub profiles. |
| [sardine-github](skills/sardine-github/SKILL.md) | Git commits, PRs, or GitHub actions | Manages branches, commits, PRs, issues, releases, and repo metadata safely with zero AI slop. |
| [sardine-launch](skills/sardine-launch/SKILL.md) | Starting a new project or roadmap | Guides idea intake, visual storyboard approval, private repo bootstrap, `state.json`, Milestone Cards, and a repeatable Loop Prompt with Draft PR gates. |

Skill dependencies:

- `sardine-mode` routes into all 8 specialist skills.
- `sardine-design` hands off to `sardine-verify`.
- `sardine-motion` hands off media and deck checks to `sardine-verify` and inherits `sardine-design` tokens for HTML decks.
- `sardine-review` references `sardine-verify`, `sardine-prose`, and `sardine-github` in its pre-commit gate.
- `sardine-readme` builds on `sardine-prose`.
- `sardine-github` builds on `sardine-prose` and `sardine-review`.
- `sardine-launch` integrates `sardine-mode`, `sardine-design`, `sardine-verify`, `sardine-review`, `sardine-prose`, and `sardine-github`.

## Bundled Scripts (Zero Dependencies)

| Script | Purpose |
| :--- | :--- |
| [check-prose.py](skills/sardine-prose/scripts/check-prose.py) | Scans Markdown/text (`--readme`) and source comments (`--code`) for `U+2014` em dashes, AI-slop filler, and broken relative links. |
| [preflight-diff.py](skills/sardine-review/scripts/preflight-diff.py) | Scans git diffs and commits for `[DEBUG-*]` probes, secret leaks, `.env` files, AI `Co-Authored-By` trailers, and doc em dashes. |
| [render-banner.mjs](skills/sardine-readme/scripts/render-banner.mjs) | Audits README SVG banners for GitHub CSP safety and renders light, dark (`#0d1117`), and reduced-motion PNGs. |
| [validate-timeline.py](skills/sardine-motion/scripts/validate-timeline.py) | Validates `timeline.json` durations, gaps/overlaps, cue bounds, and static-hold thresholds. |
| [check-framing.mjs](skills/sardine-motion/scripts/check-framing.mjs) | Runs zero-dep CDP framing audits (`--serve` multi-scene iframe support, scrollbars, clipping, broken images, remote fonts, face clearance). |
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
- Optional `ffmpeg` (plus external tools such as `hyperframes`, `take-one`, `reanimate`, `real-sound`, or `earshot` when installed) for video rendering and audio checks in `sardine-motion`.
- Optional subagent delegation in your harness for `sardine-mode` context isolation and fresh-eyes review.

## Customization

Keep personal settings (workspace rules, temporary preferences, or project overrides) in your `AGENTS.md` or `CLAUDE.md` so upstream skill updates remain clean.

## License

[MIT](LICENSE)
