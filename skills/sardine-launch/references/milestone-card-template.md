# Milestone Card Template

Use this structure for `docs/milestones/M<k>-<slug>.md`. Pair with `docs/roadmap/state.json` and `docs/roadmap/LOOP_PROMPT.md` so the user runs one zero-edit prompt on loop across fresh sessions.

```markdown
# M<k>: <Imperative Milestone Title>

## Kickoff Header
- **Locked Project Root:** `<abs-project-root>`
- **Model Tier:** `planner-executor` | `visual-fast` | `deep-reasoning`
- **Track:** `foundation` | `<parallel-track-name>` | `integration` | `release`
- **Branch:** `feat/m<k>-<slug>` (from updated `main`)
- **Parallel Safety:** `Sequential (Phase A)` | `Parallel-Safe with M<other> (git worktree)` | `Integration Gate` | `Release Gate`
- **Active Skills:** `sardine-mode` [, `sardine-design`, `sardine-verify`, `sardine-review`, `sardine-github`, `sardine-cover`, `sardine-readme`]
- **Shell PATH Preflight:** `<export PATH="..." if needed>`

## Read First
- `docs/roadmap/state.json`
- `.antigravity/state.md`
- `AGENTS.md`
- `docs/PLAN.md` (sections: <exact section names>)
- `docs/storyboard/STORYBOARD.md` (required for UI/visual milestones; inspect approved PNG frames before coding)

## Goal & Observable Outcome
<2-3 concrete sentences describing the vertical slice and what a real user or test observes when done.>

## Files Owned (Scope Boundary)
- Create / Modify: `<explicit paths matching state.json files_owned>`
- Do NOT touch: `<files owned by parallel tracks or out-of-scope modules>`

## Frozen Contracts to Respect
- <Exact types, CLI flags, schemas, or API routes frozen in earlier milestones.>

## Vertical-Slice TDD Steps
1. Write failing behavioral test(s) covering `<seam>`.
2. Implement smallest root-cause code to pass.
3. Refactor cleanly with formal comments only (no narration slop, no em dashes).

## Overlooked-Bug & Edge-Case Sweep (Mandatory Before Proof Gate)
- Check changed code for: async races, resource/worker/handle leaks, offline/timeout/permission failures, cross-OS path quirks, security/auth edge cases, and performance regressions.

## Verification Commands (Must Run Fresh After Final Edit)
```bash
<exact scoped commands matching state.json verify_cmd>
```

## Context-Weight Circuit Breaker
- If this session exceeds ~25-30 turns or hits Strike-2 on the same assumption: STOP, leave status `"in_progress"` in `docs/roadmap/state.json`, rewrite `.antigravity/state.md` (`<= 35` lines), commit WIP locally on `feat/m<k>-<slug>`, and hand off to a fresh chat.

## Exit Gate
1. Overlooked-Bug Sweep completed and all verification commands pass fresh after final edit.
2. Run `sardine-review` security/deslop preflight (zero secrets, zero untracked scratch files, zero em dashes in docs).
3. Mark ONLY `M<k>` `"done"` in `docs/roadmap/state.json` (with `completed_at`, `commit`, `verification_note`), check off `M<k>` in `docs/PLAN.md`, and rewrite `.antigravity/state.md` (`<= 35` lines).
4. Push `feat/m<k>-<slug>` and open a Draft PR (`gh pr create --draft`) with `## Summary` and exact `## Verification` output.
5. STOP after this single milestone and return a `<= 15`-line summary of what passed, the Draft PR URL, and which milestone + model tier is next.
```
