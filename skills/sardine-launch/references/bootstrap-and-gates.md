# Sardine Launch: Visual Storyboard, Bootstrap & Parallelism Reference

Load this reference during Phase 1.5 (Visual Storyboard) and Phase 2 (Repo Bootstrap).

## Visual Storyboard Checklist (Phase 1.5)

Mandatory for any project with a desktop GUI, web UI, mobile app, 3D stage, or visual artifact (skip only for pure headless CLIs, libraries, or daemons):

1. **Render 3 to 5 High-DPI Frames (`1280x800` @ 2x):**
   - Primary stage / hero view using real subject fidelity (actual UV-mapped 3D model or real data sample, never fake cartoon placeholder geometry).
   - Primary interaction / popover / editor state.
   - Output / export / alternate-state view.
   - Alternate theme or compact viewport.
2. **Pre-Render Anti-Slop Gate:**
   - Match the surface mode (`Experience` canvas-first, `Operate` calm utility, or `Persuade` editorial) instead of defaulting to a 3-column dashboard rail.
   - Strip filler privacy/telemetry copy (`Offline · Zero telemetry`), middle-dot meta strips, and redundant subtitles.
   - Zero one-sided (`3px`) accent bars on rounded cards; declare elevation once per surface (border OR shadow).
   - Ground palette, typography, and spacing in the user's explicit references or approved `sardine-design` preset.
3. **Iterate & Commit:** Present rendered PNGs inside a `STORYBOARD.md` artifact and iterate until explicit user approval. Save approved `docs/storyboard/STORYBOARD.md` and `docs/storyboard/*.png` into the repo during bootstrap and set `"has_ui": true` + `"storyboard": "docs/storyboard/STORYBOARD.md"` in `docs/roadmap/state.json`.

## Bootstrap Pack Manifest (Phase 2)

Create inside `<workspace-root>/<Project>/` after checking `gh auth status` and required local toolchains (`cargo`, `node`, `pnpm`, `go`, `python`, etc.):

- `LICENSE` (chosen OSS license)
- `.gitignore` (stack-appropriate; blocks `.env`, secrets, build artifacts, temp files)
- `AGENTS.md` (locked project root, stack, architecture invariants, exact verification commands, active `sardine-*` skills)
- `.antigravity/state.md` (`<= 35` lines: active branch, current milestone, verified baseline, next action)
- `docs/PLAN.md` (architecture diagram, frozen data/API contracts, milestone table, re-plan triggers)
- `docs/roadmap/state.json` (machine-readable milestone queue: `id`, `title`, `phase`, `track`, `status`, `depends_on`, `branch`, `model_tier`, `files_owned`, `card`, `verify_cmd`, `commit`, `completed_at`, `verification_note`; optional `"has_ui": true` + `"storyboard"`)
- `docs/storyboard/STORYBOARD.md` + `docs/storyboard/*.png` (when `"has_ui": true`)
- `docs/milestones/M<k>-<slug>.md` (from [milestone-card-template.md](milestone-card-template.md))
- `docs/roadmap/LOOP_PROMPT.md` (from [loop-prompt-template.md](loop-prompt-template.md); record required shell `PATH` entries)

Run `python3 <skill-dir>/scripts/validate-roadmap.py "<project-root>"` before committing, and register the project in any parent multi-project `AGENTS.md` registry.

## Model-Agnostic Role Tiers & Two-Phase Parallelism (Phase 3)

Never hardcode vendor model names inside reusable skills; assign abstract role tiers in `state.json` and Milestone Cards:

| Role Tier | When to Use | Token / Quality Profile |
| :--- | :--- | :--- |
| `deep-reasoning` | Grilling, architecture, hard root-cause debugging, security/auth/DB/FFI audits | Highest reasoning depth; reserve for high-impact decisions. |
| `planner-executor` | Core backend, state machines, APIs, tests, integrations, final verification | Frontier planner + fast executor (hybrid orchestrator when available). |
| `visual-fast` | UI components, `sardine-design` tokens/CSS, A4 print/PDF, READMEs, landing pages | Fast, crisp visual craft at lower token cost. |

Parallel execution rules:
- **Phase A (Sequential Foundation):** Build foundational slices (`M1`, `M2`: schema, domain types, storage, API contracts) sequentially until shared contracts are frozen and merged to `main`.
- **Phase B (Controlled Parallelism, max 2 tracks):** Only after contracts are frozen, run at most 2 strictly disjoint tracks in parallel (validated by `validate-roadmap.py` for zero overlapping `files_owned`). Run the second track in `git worktree add ../<Project>-wt-<track> -b feat/<id>` using the same Loop Prompt with `track=<name>`.
- **Phase C (Integration & Release Gate):** Merge parallel Draft PRs into `main`, then run dedicated Integration and Release milestones (`sardine-verify`, `sardine-review`, `sardine-cover`, `sardine-readme`).
