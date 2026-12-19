---
name: sardine-verify
description: "Vertical-slice behavior testing and surface-adaptive real-artifact verification across web UIs, print PDFs, APIs, CLIs, binaries, and docs with strict VERIFIED | NOT VERIFIED | INCONCLUSIVE verdicts."
license: MIT
metadata:
  version: "2.2.0"
---

# Sardine Verify

Prove every change works the way a real human experiences it. Compiles, mocked dev fallbacks, and self-reports never count as proof.

**Fresh Evidence Iron Law:** Never say "should pass", "looks fixed", or "probably works". Every verdict MUST cite a fresh command executed **after the final edit**.

## 1. Tier 1: Fast Vertical-Slice Behavioral Tests (During Coding)

- **Pick deep public seams first.** Test at the public boundary (HTTP route, CLI entrypoint, exported service/store, rendered ARIA interface) without reaching into internals.
- **Red-First Gate:** On bug fixes and non-trivial features, write one failing test for one observable behavior -> watch it fail for the right reason -> smallest root-cause fix -> green -> repeat. Never write bulk speculative test suites up front.
- **Reject weak tests:**
  - *Implementation-coupled:* mocks internal collaborators or breaks on behavior-preserving refactors.
  - *Tautological:* recomputes expected values using the code under test. Expected values must come from an independent spec or known-good literal.

## 2. Tier 2: Surface-Adaptive Real-Artifact Proof (Before Claiming Done)

Match verification to the real built surface and whatever tooling exists in the environment:

| Surface | Real-Artifact Proof | Missing-Tool Honesty Rule |
| :--- | :--- | :--- |
| **Web UI / Print PDF** | Serve real production build (`vite preview`, `next start`, static file) and inspect via any installed browser tool (`playwright-cli`, project Playwright/Cypress/Vitest browser runner, headless Chromium/Brave `--screenshot`/`--print-to-pdf`, or an interactive browser verification pass). | If no browser binary is available, run production build + semantic DOM/a11y seam tests and report `INCONCLUSIVE` for visual-only checks; never fake `VERIFIED`. |
| **HTTP API / Backend / DB** | Boot real server/handler against an isolated test DB or fixture; send real requests (`curl` / integration harness); assert status codes, response schemas, and persisted state. | Never claim DB/auth behavior is verified from unit mocks alone. |
| **CLI / Library / Binary** | Build real release/production target; invoke real binary/entrypoint in a temp dir on normal + edge-case inputs; assert stdout/stderr, exit code, and output files. | Always verify on clean temp paths, never dirty repo fixtures. |
| **Video / Animation / Banner / Deck** | Run automated CDP zero-cutoff framing checks (`0` clipping, `0` scrollbars, `0` face overlaps), inspect Gate 2 Look Proof stills and decoded final-MP4 frames (frame 0, transition strips, max `~3.5s` static hold), verify `earshot` realness (`p_real >= 0.77`) + `-14.0 +- 0.5 LUFS` + `earshot critique` `launch-grade` (or `ffmpeg` `ebur128`), and inspect light/dark + `prefers-reduced-motion` renders for animated SVG banners or 60 fps/keyboard/print-PDF for decks per `sardine-motion`'s `references/qa-checklist.md`. | If no render or browser inspection ran, report `INCONCLUSIVE`; never claim a video, banner, or animation works from code alone. |
| **Docs / Config / Skills** | Run real schema, link, grep, lint, and render checks where applicable. | Inspect actual output, not assumptions. |

### Human-Like UI & Browser Craft Rules
1. **Navigate like a human:** Locate elements by accessible roles, labels, and visible text (stable `data-testid` only when no semantic label exists). Exercise real clicks, forms, keyboard navigation (`Tab`, `Enter`/`Space`, `Escape` focus restoration), full reloads for persistence, and real network/storage side effects.
2. **Optional Fast Browser Lever (`playwright-cli`, when installed):**
   - Run from an isolated temp dir (`mkdir -p /tmp/verify-<slug> && cd /tmp/verify-<slug>`) so snapshots never pollute git repositories.
   - Launch with `playwright-cli -s=<slug> open <url>` (set `PLAYWRIGHT_MCP_EXECUTABLE_PATH` if using a custom Chromium/Brave binary).
   - Token-lean loop: `find "<label>"`, `click <ref>`, `fill <ref> "<text>"`, `press Tab`, `press Escape`, `reload`, `resize 1280 800`, `resize 360 740`, `set-color-scheme light|dark`, `set-reduced-motion reduce`, `console error`, `eval "<overflow/anti-slop/a11y check>"`, `screenshot`.
   - Tear down with `playwright-cli -s=<slug> close` and remove `/tmp/verify-<slug>`.
3. **Permanent CI/release suites:** Prefer committed deterministic Playwright/CDP harness scripts (e.g., `scripts/verify-production.mjs`) for multi-flow regression suites: zero console/page errors, `1280x800` + `360px` light/dark zero overflow, focus-ring & Escape return-focus audit, UI anti-slop DOM scan, and PNG screenshots.
4. **Automated A11y & Perf Proof:** Verify WCAG 2.2 AA invariants (accessible names, contrast, keyboard order, focus rings, `axe-core` when available), `CLS = 0`, and acceptable bundle/load budget. Inspect captured PNG screenshots or exported PDF pages directly via `read_file`.
5. **Safe cleanup:** Kill only exact spawned PIDs and temp profiles; never kill unrelated processes by name; remove untracked temporary proof directories before `git commit`.

## 3. Mandatory Verdict Output

Every verification report must end with one explicit verdict (never soften a failure):

```text
VERIFIED | NOT VERIFIED | INCONCLUSIVE
Claim: <falsifiable user action, observable metric, and pass/fail threshold>

Evidence:
- Command: <exact command run after final edit>
- Result: baseline=<...>, treatment=<...>, threshold=<...>
- Artifacts: <screenshot / log / diff paths inspected>

Reasoning:
<2-4 concise sentences naming what the evidence proves and any confounds>
```

- `VERIFIED`: real artifact meets the threshold with no confound.
- `NOT VERIFIED`: symptom remains, regressed, or missed the threshold.
- `INCONCLUSIVE`: missing baseline, noisy signal, or blocked/missing environment tool.

## 4. Project-Local `verify-<app>` Harness Recipe

When a project grows beyond a single verification script, scaffold `<repo>/.agents/skills/verify-<app>/SKILL.md` (or the repo's equivalent skill directory) with exact production build/launch/health commands, mapped user journeys using stable ARIA/IPC handles, required screenshot/media assertions, and safe teardown steps.

**Iron Gate:** Never soften `NOT VERIFIED` or `INCONCLUSIVE`, and never cite pre-edit output as proof.
