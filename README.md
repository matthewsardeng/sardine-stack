# sardine-stack

Portable agent skills for disciplined software engineering, interface design, verification, code review, technical writing, and GitHub workflows. Works in Antigravity, Claude Code, Codex, and Cursor, using optional browser or subagent tools when available and falling back cleanly when they are not.

## Skills

| Skill | Trigger | What it does |
| :--- | :--- | :--- |
| [sardine-mode](skills/sardine-mode/SKILL.md) | Automatic (core workflow) | Core engineering workflow: minimalism, vertical-slice TDD, stop-gates, formal comments, zero-slop prose, and tiered delegation. |
| [sardine-design](skills/sardine-design/SKILL.md) | UI, CSS, or PDF work | Reversible Tactile Paper UI system with domain presets, WCAG 2.2 AA, composite-only motion, and A4 print/PDF templates. |
| [sardine-verify](skills/sardine-verify/SKILL.md) | Tests or proving a change | Vertical-slice behavioral tests and real-artifact verification ending in a `VERIFIED \| NOT VERIFIED \| INCONCLUSIVE` verdict. |
| [sardine-review](skills/sardine-review/SKILL.md) | Debugging or PR review | Tight-repro debugging loop, two-axis Spec vs Standards review, performance and security checklists, and pre-commit deslop. |
| [sardine-prose](skills/sardine-prose/SKILL.md) | Docs, RFCs, or prose cleanup | Formal, anti-slop technical writing standard with strict no-em-dash discipline. |
| [sardine-readme](skills/sardine-readme/SKILL.md) | Creating or polishing a README | Asset-aware `README.md` structure combining header-first clarity with technical precision. |
| [sardine-github](skills/sardine-github/SKILL.md) | Git commits, PRs, or GitHub actions | Atomic commits, PRs, reviews, issues, releases, repo metadata, and draft-first safety gates. |

Skill dependencies:

- `sardine-mode` routes into `sardine-design`, `sardine-verify`, `sardine-review`, `sardine-prose`, `sardine-readme`, and `sardine-github`.
- `sardine-design` hands off to `sardine-verify`.
- `sardine-review` references `sardine-verify` for its pre-commit ship gate.
- `sardine-readme` builds on `sardine-prose`.
- `sardine-github` builds on `sardine-prose` and `sardine-review`.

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
- Optional subagent delegation in your harness for `sardine-mode` tiered offloading.

## Customization

Keep personal settings (local model tiers, workspace rules, or project overrides) in your `AGENTS.md` or `CLAUDE.md` so upstream skill updates remain clean.

## License

[MIT](LICENSE)
