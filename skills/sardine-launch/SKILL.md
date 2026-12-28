---
name: sardine-launch
description: "Project launcher and milestone orchestrator: Grill-Me/Fast-Track, Storyboard gate, init-roadmap.py bootstrap, Loop Prompt, Draft PRs."
license: MIT
metadata:
  version: "2.0.0"
---

# Sardine Launch (v2.0.0)

Turn an idea into a scoped, private-repo-backed project with `state.json`, Milestone Cards, and one zero-edit Universal Loop Prompt. Integrates `sardine-mode`, `sardine-design`, `sardine-verify`, `sardine-review`, `sardine-prose`, and `sardine-github`. Never hardcode personal workspace paths or vendor model names.

## 1. Phase 1: Grill-Me (or Fast-Track)

Inspect the filesystem, git state, and toolchains first; never ask answerable questions.
- **Default Grill-Me (one question at a time):** Walk through (1) product differentiator, (2) scope & v1.0 non-goals, (3) runtime/stack, (4) UX & `sardine-design` feel, (5) security/privacy/license, plus (6) **mandatory Open-Floor & Blind-Spot Gate** (surface 2-3 concrete upgrades/blind spots and ask what to add, change, or cut). Every question leads with `(Recommended)` and includes a `[Creative Upgrade]` option.
- **Fast-Track:** If the user supplies a complete spec or asks to go fast, consolidate into one 3-choice confirmation plus 2-3 blind spots.

## 2. Phase 1.5: Visual Storyboard Gate (UI/Visual Apps)

Never freeze `docs/PLAN.md` or UI cards before the user approves 3 to 5 rendered `1280x800` @ 2x storyboard frames (skip only for pure headless CLIs/libraries/daemons). Checklist and anti-slop rules live in [references/bootstrap-and-gates.md](references/bootstrap-and-gates.md).

## 3. Phase 2: Deterministic Bootstrap & Loop Handoff

Once approved, check `gh auth status` + required toolchains, write `LICENSE`, `.gitignore`, `AGENTS.md`, and `docs/PLAN.md`, then generate and validate the roadmap in one command:
```bash
python3 <skill-dir>/scripts/init-roadmap.py --root "<project-root>" --spec -
```
(`init-roadmap.py` writes `state.json`, `LOOP_PROMPT.md`, `.antigravity/state.md`, and milestone cards, then runs `validate-roadmap.py` automatically.) With explicit user approval, run `git init -b main`, commit explicit paths, and create a private remote:
```bash
gh repo create <Project> --private --source=. --remote=origin --push
```
**Always print the exact copy-paste Universal Loop Prompt** directly in your bootstrap reply (plus recommended model tier for `M1`).

## 4. Phase 3: One Milestone per Fresh Chat

Use abstract role tiers (`deep-reasoning`, `planner-executor`, `visual-fast`) mapped in personal `AGENTS.md`. Keep Phase A sequential until contracts freeze; allow max 2 disjoint `git worktree` tracks in Phase B; close with Integration/Release gates (Phase C). See [references/bootstrap-and-gates.md](references/bootstrap-and-gates.md).

- **Circuit Breaker (~25-30 turns or Strike-2):** STOP, run *Attack the Premise*, keep `"status": "in_progress"` with `blocker_or_next`, rewrite `.antigravity/state.md` (`<= 35` lines), commit WIP locally, and hand off to a fresh chat.
- **Exit Gate (strict order):** (1) Overlooked-Bug Sweep (races, leaks, offline/permission errors, path quirks, security, perf), (2) fresh `verify_cmd` after final edit, (3) `sardine-review` Mode C + `validate-roadmap.py`, (4) update ONLY the finished milestone in `state.json` + `docs/PLAN.md` + `.antigravity/state.md`, (5) push feature branch + open Draft PR (`gh pr create --draft`), (6) hard stop with `<= 15`-line summary.
