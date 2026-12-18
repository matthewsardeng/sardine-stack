# sardine-stack

The agent skills I use every day, cleaned up so anyone can use them. They work in Antigravity, Claude Code, Codex, and Cursor, using optional browser or subagent tools when available and falling back cleanly when they are not.

## Skills

| Skill | Say | What it does |
| :--- | :--- | :--- |
| [sardine-mode](skills/sardine-mode/SKILL.md) | (automatic) | Core engineering workflow: minimalism, vertical-slice TDD, stop-gates, formal comments, and tiered delegation. |
| [sardine-design](skills/sardine-design/SKILL.md) | "sardine design" / UI or PDF work | Reversible Tactile Paper UI system with domain presets, WCAG 2.2 AA, composite-only motion, and A4 print/PDF templates. |
| [sardine-verify](skills/sardine-verify/SKILL.md) | "sardine verify" / proving a change | Vertical-slice behavioral tests and real-artifact verification ending in a `VERIFIED \| NOT VERIFIED \| INCONCLUSIVE` verdict. |
| [sardine-review](skills/sardine-review/SKILL.md) | "sardine review" / debugging or PR review | Tight-repro debugging loop, two-axis Spec vs Standards review, performance and security checklists, and pre-commit deslop. |

Some skills call others. Install the ones they need too:

- `sardine-mode` routes into `sardine-design`, `sardine-verify`, and `sardine-review`.
- `sardine-design` hands off to `sardine-verify`.
- `sardine-review` references `sardine-verify` for its pre-commit ship gate.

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

- None for the core workflow, design tokens, or code review.
- Optional headless Chromium/Brave or Playwright (`playwright-cli`) for visual screenshots and A4 PDF proof in `sardine-verify` and `sardine-design`.
- Optional subagent delegation in your harness for `sardine-mode`'s tiered offloading.

## Make them yours

These are starting points. Edit them. Put personal settings, like local model tiers or workspace rules, in your `AGENTS.md` or `CLAUDE.md`, so you can update the skills without losing them.

## License

[MIT](LICENSE)
