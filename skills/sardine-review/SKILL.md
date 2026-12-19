---
name: sardine-review
description: "Tight-repro root-cause debugging loop, two-axis Spec vs Standards/Architecture diff review, performance and security preflight, and formal-comment Ponytail deslop gate."
license: MIT
metadata:
  version: "2.4.0"
---

# Sardine Review

Diagnose hard bugs from a tight red loop, review diffs across two unmerged axes, audit performance and security, and strip AI slop before shipping.

## 1. Mode A: Tight-Repro Debugging Loop

Apply whenever behavior is broken, throwing, flaky, or slow. Redact every secret (`<REDACTED>`) in commands, logs, and outputs.

1. **Build a tight red loop first.** Before theorizing in source files, construct one fast, deterministic command (focused test, `curl`, CLI fixture, or headless browser check) that drives the real bug path and asserts the exact user-visible symptom. For performance regressions, capture a same-machine baseline timing/profile first.
2. **Reproduce & minimize.** Watch the loop fail red on the exact user symptom, then cut inputs/steps one at a time until every remaining piece is load-bearing. For flaky bugs, raise reproduction rate (loop 50-100x, tighten timing) until debuggable.
3. **Hypothesize.** Write 3-5 ranked falsifiable hypotheses (`If <X>, changing <Y> produces <Z>`).
   - **Attack the Premise:** If two fixes sharing one assumption fail the same gate, stop immediately. State the premise and test it directly before writing a third fix.
4. **Instrument one variable at a time.** Prefer a debugger/REPL over logs. When logging, tag every temporary probe with `[DEBUG-<id>]` so cleanup is one grep.
5. **Fix root cause & lock regression.** Turn the minimized repro into a failing test at the real public seam -> apply the root-cause fix -> verify both the regression test and original full repro pass -> grep and delete every `[DEBUG-*]` probe and throwaway file.

## 2. Mode B: Two-Axis Diff & Architecture Review

Pin the fixed point (`git diff --merge-base <ref>` + untracked files via `git ls-files --others --exclude-standard`) and confirm the diff is non-empty. Keep both axes separate so neither masks the other. On large multi-file diffs, independent read-only subagents (inheriting the active model) may run Spec and Standards/Smells in parallel for fresh-eyes isolation, while **security, auth, DB/RLS, and native/FFI audits must run in the main session**.

### Axis 1: Spec Alignment
- Missing or partially implemented requirements (quote the spec/issue line).
- Unrequested behavior or scope creep.
- Requirements implemented with wrong edge-case behavior.

### Axis 2: Standards, Architecture, Performance & Security
- **Repo standards first:** Documented project rules override general heuristics. Skip what linters/compilers already enforce.
- **High-leverage architectural smells:** Flag duplicated logic, leaky module boundaries / feature envy, shotgun surgery, speculative generality, and shallow pass-through wrappers (deepen them into cleaner seams).
- **Performance regressions:** When a diff touches hot paths, data fetching, DB queries, bundles, or rendering, **MUST read** [references/performance-playbook.md](references/performance-playbook.md).
- **Security & secret-leak preflight:** Audit auth/RBAC, injection, PII/error leakage, and hardcoded credentials. When a diff touches auth, sessions, DB/RLS, native/FFI/IPC, file paths, CI/containers, or external input boundaries, **MUST read** [references/security-checklist.md](references/security-checklist.md).

Present findings under separate `## Spec` and `## Standards & Security` headings with a one-line count and worst finding per axis.

## 3. Mode C: Formal-Comment & Ponytail Pre-Commit Deslop Gate

Run against the branch diff before every commit or PR:

1. **Formal Comment Sweep:** Remove narration restating obvious code, decorative section banners, emojis, AI-slop chatter, stray `TODO`/`FIXME` noise, and comments excusing broken logic or workarounds. Preserve formal open-source public API docstrings, concise non-obvious *why* invariants, machine directives (`eslint-disable`, `@ts-expect-error` with brief reason), Rust `// SAFETY:` proofs, and license headers.
2. **Ponytail Cut (App Code Only):** Delete dead branches, speculative abstractions, unused helpers/dependencies, redundant defensive checks on trusted internal types, `any` casts, and deep nesting (prefer early returns). Respect `sardine-mode`'s Creative & Motion Craft Exemption: never strip intentional editorial typography, motion libraries, cinema grading, or banner/SVG craft.
3. **Deterministic Preflight & Prose Hygiene:** Run `<sardine-review-dir>/scripts/preflight-diff.py` ([scripts/preflight-diff.py](scripts/preflight-diff.py)) to catch `[DEBUG-*]` probes, secret leaks, `.env` files, AI `Co-Authored-By` trailers, and doc em dashes, plus `<sardine-prose-dir>/scripts/check-prose.py --readme <edited-docs>` (`sardine-prose`).
4. **Clean Ship Gate:** Confirm dedicated feature branch (never push directly to `main`/`master`), zero untracked temporary artifacts or secrets in `git status`, and 100% green lint, typecheck, production build, and `sardine-verify` proof after the final edit.

**Iron Gate:** Always separate Spec from Standards, and never clear a diff with unfixed security/secret leaks or unverified claims.
