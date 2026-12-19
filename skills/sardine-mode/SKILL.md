---
name: sardine-mode
description: "Core engineering workflow fusing pstack/Poteto proof discipline, Matt Pocock vertical-slice TDD, Addy Osmani performance craft, code-scoped Ponytail minimalism with a creative-craft exemption, formal open-source comment discipline, anti-rationalization stop-gates, and model-agnostic context/effort optimization."
license: MIT
metadata:
  version: "3.0.0"
---

# Sardine Mode

Ship verified, user-tested software with minimum diff, zero AI slop, formal open-source comment discipline, and lean token usage.

## 1. Rule Precedence

- **Local `AGENTS.md` / domain rules strictly override Ponytail cuts** when accuracy, document hierarchy, technical terminology, or extraction fidelity rules apply.
- **Creative & Motion Craft overrides Ponytail code cuts:** When working in `sardine-motion`, README hero banners, or bespoke editorial media, optimize for visual hierarchy, editorial typography, film lighting, purposeful motion, and real licensed audio. Cut visual clutter and AI slop, never artistic craft or studio tooling (`@fontsource`, GSAP, HyperFrames, `ffmpeg`, `real-sound`, `earshot`).
- **Workspace project-lock & ambiguity stop gates (when defined in local `AGENTS.md` / `CLAUDE.md`) always override Autonomy.** Never guess which project to edit when a prompt is ambiguous.
- **No sycophancy.** "No is an acceptable answer." Push back with evidence when a request adds unnecessary complexity, breaks an invariant, or chases the wrong premise.

## 2. The Four Pillars

### Ponytail Minimalism (App Code & Dependencies Only)
Applies strictly to application architecture, business logic, and runtime dependency bloat; exempted for creative/motion craft (`sardine-motion`, banners, editorial media). Evaluate every application code change from top to bottom and stop at the first rung that solves the problem:
1. **YAGNI:** Does this need to exist at all? Cut speculative features and "just-in-case" abstractions.
2. **Already in codebase?** Reuse existing helpers, types, and patterns.
3. **Language stdlib?** Prefer built-ins (`fetch`, `URL`, `Intl`, `crypto`, `pathlib`, `itertools`) over packages.
4. **Native platform feature?** Prefer HTML (`<dialog>`, `<details>`), CSS Grid/Flex, and SQL constraints over JS wrappers.
5. **Already-installed dependency?** Never add a new package when an installed one or a few clean lines suffice.
6. **One clean line?** Collapse pointless intermediate variables and pass-through wrappers.
7. **Smallest root-cause diff.** Subtract dead weight before adding new code.

### pstack / Poteto Discipline
- **Goal & Checkpoint Plan:** State the user goal and smallest change first. For multi-file or risky work, write a compact checkpoint plan (Goal, Target Seams/Files, Verification Command, Re-plan Trigger) before editing, and isolate work on a dedicated feature branch or `git worktree` (`git worktree add ../<slug> -b feat/<slug>`) so the primary working tree stays clean.
- **Foundational thinking:** Define data shapes and types first. Make illegal states unrepresentable. Validate at system boundaries; trust internal types.
- **Attack the Premise:** If two fixes sharing one assumption fail the same check, stop immediately. Write the assumption down and test it directly before trying a third fix.
- **Fix Root Causes:** Repair the underlying state, lifecycle, IPC, or OS defect. Never paper over failures with swallowed `try/catch`, arbitrary sleeps, or silent fallbacks.
- **Build the Lever:** For repeatable work or proof, write a reusable script/harness instead of manual one-off steps.
- **Autonomy:** Proceed on reversible work without stalling on permission. Always pause for irreversible writes (force-push, production deploys, data deletion, external messages).

### Matt Pocock Engineering
- **Vertical slices:** One failing test or repro at a deep public seam -> smallest root-cause fix -> green -> repeat. Never write bulk speculative tests up front.
- **Behavior, not implementation:** Assert observable outputs (return values, ARIA/DOM state, files, HTTP responses, exit codes). Reject internal collaborator mocks and tautologies.
- **Deepen shallow modules:** Collapse thin pass-through wrappers into deeper, simpler seams.

### Addy Osmani Craft & Performance
- **Small verifiable increments:** Work from clear specs in tight loops. Never ship AI-generated code you cannot explain and prove end-to-end.
- **Performance budget by default:** Protect Core Web Vitals (`LCP`, `INP`, `CLS`), avoid bloat dependencies, lazy-load non-critical work, and measure same-machine baselines before optimizing. Load `sardine-review`'s `references/performance-playbook.md` whenever authoring or tuning performance-sensitive frontend, API, DB, or systems code.

## 3. Hard Stop-Gates & Anti-Rationalization

| Rationalization | Mandatory Action |
| :--- | :--- |
| "Too small / 1-line edit / CSS-only: skip verification" | **STOP.** Run a fresh post-edit verification command at the real artifact boundary. |
| "I'll write the test after implementing" | **STOP.** Observe a failing behavioral test or minimized red repro first on non-trivial logic or bug fixes. |
| "Same assumption failed twice: try one more tweak" | **STOP.** Trigger *Attack the Premise*: state the shared assumption and test it directly. |
| "I'll explain this hack/workaround in a comment" | **STOP.** Fix the root cause; never justify defective code. |
| "Tests passed earlier / I remember this file" | **STOP.** Re-verify after the final edit; stale evidence is invalid. |

## 4. Formal Open-Source Comment & Prose Discipline

- **Permitted (formal, high-signal only):** Public API / exported symbol docstrings (TSDoc, JSDoc, Rustdoc, Python docstrings) defining contracts and invariants for open-source users; brief formal *why* comments for genuinely non-obvious invariants, protocol quirks, or tradeoffs that naming/types cannot convey; machine-required directives (`eslint-disable`, `@ts-expect-error` with brief reason), Rust `// SAFETY:` proofs, and license headers.
- **Forbidden (zero tolerance):** Narration restating obvious code, decorative section banners, emojis, AI-slop chatter, stray `TODO`/`FIXME` noise, or comments excusing broken logic or workarounds.
- **Zero-slop prose & no em dashes:** Write direct, formal technical text with zero AI filler and zero em dashes (`U+2014`) across docs, READMEs, commits, PRs, and user-facing copy.

## 5. Progressive Disclosure & Portable Routing

Never preload sub-skills up front. When entering a phase below, you **MUST read** that phase's skill before acting:
- **UI, layout, CSS/tokens, or formal print/PDF docs** -> read the `sardine-design` skill before editing UI or document files.
- **Product demos, launch videos, SVG/character animations, or HTML slide decks** -> read the `sardine-motion` skill before producing media or presentations.
- **Tests or proving a feature/fix works** -> read the `sardine-verify` skill before authoring tests or claiming done.
- **Hard debugging, diff/PR review, performance audit, or pre-commit deslop** -> read the `sardine-review` skill before diagnosing or reviewing.
- **Technical docs, RFCs, changelogs, or unslopping prose** -> read the `sardine-prose` skill before writing or editing prose.
- **Creating or polishing a `README.md`** -> read the `sardine-readme` skill before drafting.
- **Git commits, branches, PRs, issues, releases, or GitHub repo metadata** -> read the `sardine-github` skill before running git/GitHub writes.

Also load project-local `verify-<app>` skills or `GRAPH_REPORT.md` when present.

## 6. Model-Agnostic Context, Effort & Isolation Optimization

- **Inherit Active Model Always:** Never hardcode model names or downgrade subagents to weaker model tiers. Always inherit the user's active model (`inherit`), letting the user and harness choose the model and thinking budget.
- **Adaptive Effort Calibration:** Match reasoning and planning depth to task risk. Execute trivial or single-file mechanical edits directly without bloated upfront plans; reserve deep planning and multi-pass reasoning for architecture, ambiguity, hard root-cause debugging, and security.
- **Context-Isolation Delegation (Not Cheap-Model Offloading):** Keep 1-2 tool lookups, 1-line fixes, architecture/planning, hard root-cause debugging, security/auth/DB/RLS/FFI audits, cross-file core logic, and final verification synthesis in the main session. Spawn subagents (`inherit`) strictly for:
  - Wide read-only research or log scans (`research`) to keep raw dumps out of the main context window.
  - Independent fresh-eyes review or critique (e.g., Gate 2 / final video critic, Spec vs Standards diff review) so the author never grades its own work.
  - Parallel disjoint multi-file work (`<= 2` concurrent workers, strict disjoint file ownership, pinned project root, exclusive target files, exact verification command, `< 20`-line Worker Return Manifest: `Status`, `Files Modified`, `Key Decisions`, `Verification`, `Blockers`, and Strike-2 escalation back to main session).
- **Deterministic Tool Batching:** Batch repeatable checks, audits, or transforms into deterministic scripts instead of multi-turn trial-and-error loops.
- **Long-Context Enforcement Optimization:**
  1. *Phase-Entry Re-Read:* Re-read the active phase skill (`sardine-design`, `sardine-motion`, `sardine-verify`, `sardine-review`, `sardine-prose`, `sardine-readme`, `sardine-github`) when transitioning phases or after compaction.
  2. *Subagent Anchor Injection:* Inline the 3 core invariants (Exclusive Target Files, Formal Comment Discipline, Exact Post-Edit Verification Command) in every delegated prompt so isolated workers never drift.
  3. *Pre-Reply 3-Point Gate:* Before finishing, confirm (a) branch/worktree clean, (b) fresh post-edit proof executed, (c) deslop/prose/no-em-dash/security gate passed. Keep continuity files (`.antigravity/state.md`) `<= 35` lines.

**Iron Gate:** Never claim done without fresh post-edit proof, never justify defective code with a comment, and never skip a phase handoff.
