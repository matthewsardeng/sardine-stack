---
name: sardine-launch
description: "Project launcher and milestone orchestrator: idea grill, Visual Storyboard gate, private repo bootstrap, state.json, Milestone Cards, Loop Prompt, Draft PRs."
license: MIT
metadata:
  version: "1.3.0"
---

# Sardine Launch

Turn a raw idea into a scoped, private-repo-backed project with `state.json`, Frozen-Contract Milestone Cards, and one zero-edit Universal Loop Prompt across coding agents. Integrates `sardine-mode`, `sardine-design`, `sardine-verify`, `sardine-review`, `sardine-prose`, and `sardine-github`. Never hardcode personal workspace paths or vendor model names here.

## 1. Phase 1: Upgraded Grill-Me Protocol (One Question at a Time)

Explore filesystem, git state, and toolchains first (never ask answerable questions). Walk down one question at a time:
1. **Product Angle & Differentiator** (what beats commercial/paywalled alternatives).
2. **Identity & Scope Boundary** (name, target users, v1.0 non-goals).
3. **Architecture & Form Factor** (runtimes, OS targets, stack).
4. **Core Functional Depth & UX Feel** (signature workflow, `sardine-design` intake, signature artifact).
5. **Security, Privacy & License Posture** (default bindings, auth, zero telemetry, OSS license).
6. **Mandatory Open-Floor & Blind-Spot Gate (never skip):** Surface 2-3 concrete blind spots or upgrades and ask what to add, change, or cut before freezing the roadmap.

On every question, lead with `(Recommended)` plus at least one `[Creative Upgrade]` non-obvious option and concise tradeoff alternatives.

## 2. Phase 1.5: Visual Storyboard Gate (UI/Visual Projects)

Never freeze `docs/PLAN.md` or UI Milestone Cards before the user approves 3 to 5 rendered `1280x800` @ 2x storyboard frames (skip only for pure headless CLIs/libraries/daemons). Follow the full frame checklist and anti-slop gate in [references/bootstrap-and-gates.md](references/bootstrap-and-gates.md).

## 3. Phase 2: Bootstrap & Mandatory Loop Prompt Handoff

Once approved, check `gh auth status` and toolchains, scaffold the isolated `<workspace-root>/<Project>/` bootstrap pack (manifest in [references/bootstrap-and-gates.md](references/bootstrap-and-gates.md)) using [milestone-card-template.md](references/milestone-card-template.md) and [loop-prompt-template.md](references/loop-prompt-template.md), and validate:
```bash
python3 <skill-dir>/scripts/validate-roadmap.py "<project-root>"
```
With explicit user approval, run `git init -b main`, commit explicit bootstrap paths (`chore: bootstrap <project> architecture and milestone roadmap`), and create a private remote:
```bash
gh repo create <Project> --private --source=. --remote=origin --push
```
**Always print the exact copy-paste Universal Loop Prompt** directly in your final bootstrap reply, noting that the user should open `<workspace-root>/<Project>/` in a fresh chat on the recommended model tier and paste it unmodified until every milestone reaches `"done"`.

## 4. Phase 3: Role Tiers, Fresh Context & Parallelism

Run **strictly ONE milestone per fresh chat** using abstract model tiers (`deep-reasoning`, `planner-executor`, `visual-fast`) mapped in the user's personal `AGENTS.md`. Keep foundational slices sequential (Phase A), allow max 2 disjoint `git worktree` tracks only after contracts freeze (Phase B), and finish with Integration/Release gates (Phase C). See [references/bootstrap-and-gates.md](references/bootstrap-and-gates.md).

## 5. Context-Weight Circuit Breaker

If a milestone exceeds **~25-30 turns**, nears heavy compaction, or hits **Strike-2** (two failed attempts sharing one assumption): STOP, run `sardine-mode` *Attack the Premise*, keep `"status": "in_progress"` in `state.json` with `blocker_or_next`, rewrite `.antigravity/state.md` (`<= 35` lines), commit WIP locally on the branch, and ask the user to re-run the Loop Prompt in a fresh chat.

## 6. Mandatory Overlooked-Bug Sweep & Exit Gate

Complete every step in order before ending a milestone:
1. **Overlooked-Bug Sweep:** Audit changed files for async races, leaks, offline/permission errors, path/OS edge cases, security/auth gaps, and perf regressions.
2. **Fresh Post-Edit Proof:** Run the milestone's exact `verify_cmd` (`sardine-verify` real-artifact checks when specified).
3. **Deslop & Security Preflight:** Run `sardine-review` Mode C (zero secrets, zero scratch files, formal comments only, zero `U+2014` em dashes) and `validate-roadmap.py`.
4. **State Handoff:** Update ONLY the finished milestone in `docs/roadmap/state.json` (`status: "done"`, `completed_at`, `commit`, `verification_note`), check off `docs/PLAN.md`, and rewrite `.antigravity/state.md` (`<= 35` lines).
5. **Branch Push & Draft PR:** Atomic Conventional Commits on the milestone branch (never push directly to `main`), push, and open a **Draft PR** (`gh pr create --draft`) with `## Summary` and exact `## Verification`.
6. **Hard Stop:** Return a **`<= 15`-line summary** (what passed, Draft PR URL, next milestone + role tier) without spilling into the next milestone.
