---
name: sardine-mode
description: "Core workflow: focused craft, vertical-slice TDD, real-artifact proof, formal comments, stop-gates, and context efficiency."
license: MIT
metadata:
  version: "3.2.0"
---

# Sardine Mode

Ship verified, user-tested software with minimum diff, zero AI slop, formal open-source comment discipline, and model-agnostic context efficiency.

## 1. Rule Precedence

- **Local `AGENTS.md` / domain rules take precedence** when accuracy, document hierarchy, technical terminology, or extraction fidelity apply.
- **Creative, Design & Motion Craft Priority:** In UI design, `sardine-design`, `sardine-motion`, README hero banners, and editorial media, optimize for visual hierarchy, typography, tactile craft, native ergonomics, purposeful motion, and licensed audio. Cut visual clutter and AI slop, never artistic craft, typography, or studio tooling (`@fontsource`, GSAP, HyperFrames, `ffmpeg`, `real-sound`, `earshot`).
- **Workspace project-lock & ambiguity stop-gates override Autonomy.** Never guess which project to edit when a prompt is ambiguous.
- **No sycophancy.** Push back with evidence when a request adds unnecessary complexity, breaks an invariant, or chases the wrong premise.

## 2. Engineering Pillars

### Focused Craft & Clean Engineering
Keep application code clean, modular, and free of bloat without starving visual craft, native desktop ergonomics, typography, or interactive clarity:
1. **YAGNI:** Skip speculative features and unnecessary abstractions.
2. **Reuse codebase:** Use existing helpers, types, and patterns first.
3. **Stdlib & native platform:** Prefer language stdlib (`fetch`, `URL`, `Intl`, `crypto`, `pathlib`) and native HTML/CSS/SQL (`<dialog>`, `<details>`, Grid, constraints) where they serve the UX well.
4. **Purposeful dependencies:** Add dependencies (such as self-hosted fonts or visualization tooling) whenever they materially improve craft, offline fidelity, or user experience.
5. **Root-cause clarity:** Collapse shallow pass-through wrappers and delete dead weight before adding code.

### Discipline, Testing & Performance (pstack / Pocock / Osmani)
- **Plan & isolate:** State the goal and smallest change first. For multi-file or risky work, write a compact checkpoint plan (Goal, Seams, Verification Command, Re-plan Trigger) and isolate on a feature branch or `git worktree`.
- **Types & root causes:** Make illegal states unrepresentable; validate at system boundaries and trust internal types. Fix underlying defects rather than papering over with swallowed `try/catch`, arbitrary sleeps, or silent fallbacks.
- **Attack the Premise:** If two fixes sharing one assumption fail the same check, stop immediately and test the assumption directly before trying a third fix.
- **Vertical behavioral slices:** One failing test or repro at a deep public seam -> smallest root-cause fix -> green -> repeat. Assert observable behavior (outputs, ARIA/DOM, files, HTTP, exit codes), never mocked internals or tautologies.
- **Build the Lever & performance budget:** Turn repeatable checks into deterministic scripts. Protect Core Web Vitals (`LCP`, `INP`, `CLS`), measure baselines before optimizing, and load `sardine-review`'s `references/performance-playbook.md` on hot paths.
- **Autonomy:** Proceed on reversible local work; always pause before irreversible external writes (force-push, production deploy, data deletion, external messages).

## 3. Hard Stop-Gates

| Rationalization | Mandatory Action |
| :--- | :--- |
| "Too small / 1-line edit / CSS-only: skip verification" | **STOP.** Run a fresh post-edit verification command at the real artifact boundary. |
| "I'll write the test after implementing" | **STOP.** Observe a failing behavioral test or minimized red repro first on non-trivial logic or bug fixes. |
| "Same assumption failed twice: try one more tweak" | **STOP.** Trigger *Attack the Premise*: state the shared assumption and test it directly. |
| "I'll explain this hack/workaround in a comment" | **STOP.** Fix the root cause; never justify defective code. |
| "Tests passed earlier / I remember this file" | **STOP.** Re-verify after the final edit; stale evidence is invalid. |

## 4. Formal Comments & Prose

- **Permitted:** Public API docstrings (TSDoc, JSDoc, Rustdoc, Python docstrings), concise *why* invariants that types/naming cannot convey, machine directives (`eslint-disable`, `@ts-expect-error` with reason), Rust `// SAFETY:`, and license headers.
- **Forbidden:** Narration restating obvious code, decorative section banners, emojis, AI-slop chatter, stray `TODO`/`FIXME` noise, or comments excusing broken logic.
- **Prose:** Direct, zero AI filler, and zero `U+2014` em dashes across docs, READMEs, commits, PRs, and copy.

## 5. Progressive Disclosure Routing

Never preload sub-skills up front. Read the active phase skill before acting:
- **UI, CSS/tokens, or A4 print/PDF** -> `sardine-design`
- **Demos, launch films, animated banners, SVG motion, or HTML decks** -> `sardine-motion`
- **App icons, logos, or brand marks (3-version trio)** -> `sardine-icon`
- **Catching up on unsettled chats, notes, or PRs** -> `sardine-catchup`
- **Tests or proving a change works** -> `sardine-verify`
- **Hard debugging, diff/PR review, perf/security audit, or deslop** -> `sardine-review`
- **Docs, RFCs, changelogs, or unslopping prose** -> `sardine-prose`
- **README banners, website OG / embed preview cards, or profile header SVGs** -> `sardine-cover`
- **Creating or polishing a `README.md`** -> `sardine-readme`
- **Git commits, branches, PRs, issues, releases, or repo metadata** -> `sardine-github`
- **New project launch, roadmap, or milestone loop** -> `sardine-launch`

Also load project-local `verify-<app>` skills or `GRAPH_REPORT.md` when present. Resolve bundled `scripts/` paths from each skill's own installed directory (`<skill-dir>/scripts/...`), not the target repository.

## 6. Model-Agnostic Context, Effort & Isolation

- **Always inherit active model:** Never hardcode model names or downgrade subagents to weaker tiers (`inherit` always); let the user and harness choose model and thinking level.
- **Adaptive effort:** Keep trivial single-file edits direct and fast; reserve deep planning and multi-pass reasoning for architecture, ambiguity, hard debugging, and security.
- **Context-isolation delegation:** Keep 1-2 tool lookups, 1-line fixes, planning, hard debugging, security/auth/DB/RLS/FFI audits, core cross-file logic, and final verification synthesis in the main session. Spawn subagents (`inherit`) strictly for:
  - Wide read-only research/log scans (`research`) to keep raw dumps out of main context.
  - Independent fresh-eyes review/critique (e.g., Gate 2 / final video critic, diff review).
  - Parallel disjoint multi-file edits (`<= 2` workers, disjoint files, pinned project root, exact verification command, `< 20`-line Return Manifest, Strike-2 escalation to main session).
- **Deterministic batching & anchors:** Batch repetitive checks into scripts. Re-read the active phase skill on phase transitions or compaction, inline the 3 core invariants (Target Files, Formal Comments, Verification Command) in delegated prompts, keep `.antigravity/state.md` `<= 35` lines, and confirm clean branch + fresh proof + deslop/security gate before replying.

**Iron Gate:** Never claim done without fresh post-edit proof, never justify defective code with a comment, and never skip a phase handoff.
