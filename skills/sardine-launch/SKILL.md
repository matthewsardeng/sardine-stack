---
name: sardine-launch
description: "Project launcher and milestone orchestrator: idea grill, Visual Storyboard gate, private repo bootstrap, state.json, Milestone Cards, Loop Prompt, Draft PRs."
license: MIT
metadata:
  version: "1.2.0"
---

# Sardine Launch

Turn a raw brain dump into a scoped, private-repo-backed project with machine-readable `state.json`, Frozen-Contract Milestone Cards, and **one zero-edit Universal Loop Prompt** engineered for maximum quality, fast shipping, and low token burn across Antigravity, Claude Code, Codex, and Cursor.

**Prerequisites:** Integrates natively with `sardine-mode` (vertical-slice TDD, formal comments, anti-rationalization stop-gates), `sardine-design` (UI & A4 print), `sardine-verify` (real-artifact proof), `sardine-review` (deslop & security preflight), `sardine-prose` (zero AI slop, zero `U+2014` em dashes), and `sardine-github` (draft-first PRs, zero direct pushes to `main`). Keep personal workspace paths and specific model names in your user-level `AGENTS.md` / `CLAUDE.md`, never hardcoded here.

---

## 1. Phase 1: Upgraded Grill-Me Protocol (One Question at a Time)

Never jump straight from a brain dump to code. Walk down the design tree **one question at a time** (using the harness's structured question tool when available, or numbered plain text otherwise):

1. **Product Angle & Differentiator:** What makes this beat commercial or paywalled alternatives for real humans?
2. **Identity & Scope Boundary:** Unique name, target users, and explicit non-goals for v1.0.
3. **Architecture & Form Factor:** Runtime targets (desktop OSes, CLI/daemon, mobile, web) and tech stack.
4. **Core Functional Depth & UX Feel:** Signature workflows, aesthetic direction (`sardine-design` intake when UI/print applies), and signature user artifact.
5. **Security, Privacy & License Posture:** Default bindings, auth model, zero-telemetry guarantees, OSS license.
6. **Mandatory Final Open-Floor & Blind-Spot Gate (NEVER SKIP).**

### Question Rules
- **Explore first:** Never ask anything answerable by inspecting the filesystem, git state, or installed toolchains.
- **Challenge + Creative Upgrade on every question:** Provide:
  - First option prefixed with `(Recommended)`: pragmatic, high-craft baseline.
  - At least one option prefixed with `[Creative Upgrade]`: a bold, non-obvious "10x angle" the user may not have considered.
  - Concise alternative(s) covering meaningful tradeoffs.
- **Mandatory Open-Floor & Blind-Spot Gate:** Before freezing any plan, surface **2-3 concrete blind spots or high-impact upgrades** noticed during the interview, and explicitly ask: *"What else do you want to add, change, or cut before we freeze the roadmap and bootstrap the repo?"*

---

## 1.5. Phase 1.5: Visual Storyboard & Direction Approval Gate (Mandatory for UI/Visual Apps)

For any project with a desktop GUI, web UI, mobile app, 3D stage, or visual artifact (skippable only for pure headless CLIs, libraries, or daemons), **NEVER freeze `docs/PLAN.md` or UI milestone cards before the user approves rendered storyboard frames**:

1. **Render 3 to 5 High-DPI Frames (`1280x800` @ 2x):**
   - Primary stage / hero view using **real subject fidelity** (for example, an actual Three.js UV-mapped 3D model or real data sample, never fake cartoon placeholder geometry).
   - Primary interaction / popover / editor state.
   - Output / export / alternate-state view.
   - Alternate theme or compact viewport.
2. **Pre-Render Anti-Slop Gate:**
   - Match the surface mode (`Experience` canvas-first, `Operate` calm utility, or `Persuade` editorial) instead of defaulting to a 3-column dashboard rail.
   - Strip filler privacy/telemetry copy (`Offline · Zero telemetry`), middle-dot meta strips, and redundant subtitles.
   - Zero one-sided (`3px`) accent bars on rounded cards; declare elevation once per surface (border OR shadow).
   - Ground palette, typography, and spacing in the user's explicit references or approved `sardine-design` preset.
3. **Iterate & Commit:** Present rendered PNGs inside a `STORYBOARD.md` artifact and iterate until explicit user approval. Save the approved `docs/storyboard/STORYBOARD.md` and `docs/storyboard/*.png` into the repo during Phase 2 bootstrap and set `"has_ui": true` + `"storyboard": "docs/storyboard/STORYBOARD.md"` in `docs/roadmap/state.json`.

---

## 2. Phase 2: Pre-Flight, Bootstrap & Mandatory Loop Prompt Handoff

Once the user approves the plan (and confirms any external GitHub repo creation), run one fast pre-flight check before writing files:
- Check `gh auth status` (if creating a remote repo) and required local toolchains (`cargo`, `node`, `pnpm`, `go`, `python`, etc.). Record missing prerequisites in `M1` and record required shell `PATH` entries in `docs/roadmap/LOOP_PROMPT.md` so non-interactive shells never waste turns hunting for binaries.
- Create a dedicated isolated project directory `<workspace-root>/<Project>/` (avoid polluting a shared multi-project root; global user skills inherit automatically in every project folder).
- Write the bootstrap pack:
  - `LICENSE` (chosen OSS license)
  - `.gitignore` (stack-appropriate; blocks `.env`, secrets, build artifacts, temp files)
  - `AGENTS.md` (locked project root, stack, architecture invariants, exact verification commands, active `sardine-*` skills)
  - `.antigravity/state.md` (`<= 35` lines: active branch, current milestone, verified baseline, next action)
  - `docs/PLAN.md` (architecture diagram, frozen data/API contracts, milestone table, re-plan triggers)
  - `docs/roadmap/state.json` (machine-readable milestone queue: `id`, `title`, `phase`, `track`, `status`, `depends_on`, `branch`, `model_tier`, `files_owned`, `card`, `verify_cmd`, `commit`, `completed_at`, `verification_note`; plus optional `"has_ui": true` and `"storyboard": "docs/storyboard/STORYBOARD.md"` for UI projects)
  - `docs/storyboard/STORYBOARD.md` + `docs/storyboard/*.png` (when `"has_ui": true`)
  - `docs/milestones/M<k>-<slug>.md` (using [references/milestone-card-template.md](references/milestone-card-template.md))
  - `docs/roadmap/LOOP_PROMPT.md` (using [references/loop-prompt-template.md](references/loop-prompt-template.md))
- Run the bundled validator before committing:
  `python3 <skill-dir>/scripts/validate-roadmap.py "<project-root>"`
- Register the new project in the parent multi-project `AGENTS.md` registry if one exists.
- **Private GitHub Bootstrap (with explicit user approval):**
  - `git init -b main`, stage explicit bootstrap files, commit (`chore: bootstrap <project> architecture and milestone roadmap`), and create a private repository:
    `gh repo create <Project> --private --source=. --remote=origin --push`
- **Mandatory Post-Bootstrap Output (ALWAYS DO THIS):**
  - Always print the **exact copy-paste Universal Loop Prompt** directly in the final bootstrap reply (never make the user hunt for `LOOP_PROMPT.md`).
  - Explicitly state the clean two-step handoff: the user may start from the current workspace or (recommended) open `<workspace-root>/<Project>/` as a **separate project in their IDE/app sidebar**, open a fresh chat on the milestone's recommended model tier, and paste the **exact same unmodified Loop Prompt** on repeat until all milestones reach `"done"`.

---

## 3. Phase 3: Quota-Optimal Model Tiers & Controlled Parallelism

### Model-Agnostic Role Tiers
Never hardcode vendor model names inside reusable skills; assign abstract role tiers in `state.json` and Milestone Cards, letting the user's personal `AGENTS.md` or IDE picker map them to concrete models:

| Role Tier | When to Use | Token / Quality Profile |
| :--- | :--- | :--- |
| `deep-reasoning` | Grilling, architecture, hard root-cause debugging, security/auth/DB/FFI audits | Highest reasoning depth; reserve for high-impact decisions. |
| `planner-executor` | Core backend, state machines, APIs, tests, integrations, final verification | Frontier planner + fast executor (hybrid orchestrator when available; ~20-25% quota savings). |
| `visual-fast` | UI components, `sardine-design` tokens/CSS, A4 print/PDF, READMEs, landing pages | Fast, crisp visual craft at lower token cost. |

### Fresh Context Beats Long Threads
- **Strictly ONE milestone per fresh chat** via the Universal Loop Prompt. Never spam `"continue"` across 50+ turns inside one bloated conversation.
- **Two-Phase Parallelism (No Blind Swarms):**
  - **Phase A (Sequential Foundation):** Build foundational slices (`M1`, `M2`: schema, domain types, storage, API contracts) sequentially until shared contracts are **frozen and merged to `main`**.
  - **Phase B (Controlled Parallelism, max 2 tracks):** Only after contracts are frozen, run at most 2 strictly **disjoint** tracks in parallel (validated mechanically by `validate-roadmap.py` for zero overlapping `files_owned`). Run the second track in a dedicated `git worktree` (`git worktree add ../<Project>-wt-<track> -b feat/<id>`) using the same Loop Prompt with `track=<name>`.
  - **Phase C (Integration & Release Gate):** Merge parallel Draft PRs into `main`, then run dedicated Integration and Release milestones (`sardine-verify` real-artifact proof, `sardine-review` audit, `sardine-readme`).

---

## 4. Context-Weight Circuit Breaker

Every milestone execution enforces this safety valve:
- If a session exceeds **~25-30 turns**, approaches heavy context compaction, or hits **Strike-2** (two failed attempts sharing one assumption):
  1. **STOP** immediately. Do not burn quota spiraling in a stale context.
  2. Apply `sardine-mode`'s *Attack the Premise* diagnosis if blocked.
  3. Keep the milestone `"status": "in_progress"` in `docs/roadmap/state.json` with a concise `blocker_or_next` note, rewrite `.antigravity/state.md` (`<= 35` lines), commit WIP locally on the milestone branch, and tell the user to run the exact same Loop Prompt in a fresh chat.

---

## 5. Mandatory Overlooked-Bug Sweep & Milestone Exit Gate

A milestone is ONLY complete when every step below passes in order:
1. **Overlooked-Bug & Edge-Case Sweep:** Before declaring done, actively audit changed files for async races, resource/worker/handle leaks, offline/timeout/permission errors, path/OS edge cases, security/auth gaps, and performance regressions.
2. **Fresh Post-Edit Proof Gate:** Run the milestone's exact `verify_cmd` (tests, lint, typecheck, build, and `sardine-verify` real-artifact checks when specified) *after* the final edit.
3. **Deslop & Security Preflight:** Run `sardine-review` Mode C (zero secrets, zero untracked scratch files, formal comments only, zero `U+2014` em dashes in docs/prose). Run `validate-roadmap.py` after updating `state.json`.
4. **State Handoff:** Update ONLY the completed milestone in `docs/roadmap/state.json` (`"status": "done"`, `completed_at`, `commit`, `verification_note`), check off the milestone in `docs/PLAN.md`, and rewrite `.antigravity/state.md` (`<= 35` lines).
5. **Branch Push & Draft PR:** Make atomic Conventional Commits on the milestone branch (never push directly to `main`), push the branch, and open a **Draft PR** (`gh pr create --draft`) with `## Summary` and exact `## Verification` output.
6. **Hard Stop & Compact Summary:** Stop strictly after this single milestone and return a **`<= 15`-line summary** stating what passed, the Draft PR URL, and which milestone + role tier is next (never spill into the next milestone).
