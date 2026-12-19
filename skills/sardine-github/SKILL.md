---
name: sardine-github
description: "Git and GitHub workflow discipline covering branches, atomic commits, PRs, reviews, issues, releases, repo About/topics metadata, and draft-first safety gates with zero AI slop and zero em dashes."
license: MIT
metadata:
  version: "1.4.0"
---

# Sardine GitHub

Execute Git and GitHub workflows with atomic history, factual briefings, strict draft-first safety gates, zero AI slop, and zero em dashes.

**Prerequisites:** Follow `sardine-prose` on all Git and GitHub prose (zero AI slop, zero `U+2014` em dashes), and run `sardine-review` Mode C (deslop and security preflight) before committing.

## 1. Draft-First Safety Gates

- **Autonomous local actions:** Read-only `git` and `gh` queries, feature branch creation, selective staging, and local commits on a feature branch may proceed without pausing.
- **Mandatory pause before external or destructive writes:** Always confirm with the user first (unless explicitly commanded in the current prompt) before running: `git push`, `gh pr create`/`merge`/`comment`, `gh issue create`/`comment`, `gh release create`, `gh repo edit`, pushing tags, or any history rewrite (`rebase`, `amend`, `force-push`).
- **Hard prohibitions:** Never push directly to `main` or `master`. When asked to update `main`, open and merge a PR (`gh pr create` + `gh pr merge`), then sync local `main` (`git pull --ff-only`) and delete the merged branch. Never force-push, rebase, or amend already-pushed commits (especially on externally synced branches such as Lovable-connected repos). Never pass `--no-verify` to bypass hooks.

## 2. Branches & Atomic Commits

- **Branch naming:** Use scoped prefixes (`feat/<slug>`, `fix/<slug>`, `docs/<slug>`, `refactor/<slug>`, `chore/<slug>`).
- **Atomic staging:** Keep one logical change per commit. Stage explicit file paths (`git add <paths>`); never blindly run `git add -A` when untracked scratch files or secrets could exist.
- **Commit message contract:**
  - Respect the repository's existing commit convention first (`git log -n 10 --oneline`, local `AGENTS.md`/`CLAUDE.md`).
  - Default when unspecified: Conventional Commits (`<type>(<optional-scope>): <imperative lowercase summary>`, `<= 72` chars, no trailing period). Standard types: `feat`, `fix`, `refactor`, `perf`, `docs`, `test`, `build`, `ci`, `chore`.
  - Optional body (wrap at 72 chars): state *why* the change was made, key tradeoffs, or breaking changes. Do not narrate the diff file by file.
- **Zero trailers and zero slop:** Never add `Co-Authored-By:` AI trailers, tool attribution lines, emoji spam (unless repo rules require gitmoji), or em dashes.

## 3. Pull Requests & Review Responses

- Inspect the full branch diff (`git diff --merge-base <base>...HEAD` and `git log <base>..HEAD --oneline`) before drafting.
- **Title:** Concise, imperative, matching repo commit style (`<= 72` chars).
- **Body (briefing style; omit empty sections):**
  - `## Summary`: 2-4 factual bullets explaining what changed and why.
  - `## Verification`: Exact commands run and observed results (pass counts, exit codes, or artifact paths). Never write "tested locally" without evidence.
  - `## Notes` or `## Breaking Changes`: Include only if reviewers need migration steps, caveats, or follow-ups.
  - Reference issues with `Closes #<n>` only when actually resolved.
- **Review responses:** Direct, factual, grounded in code or evidence, zero sycophancy ("Great catch!"). State the change made and cite the commit SHA.

## 4. Issues & Bug Reports

- Search existing issues first (`gh issue list --search "<query>"`) to avoid duplicates.
- Structure concisely: Problem statement, Expected vs Actual behavior, Minimal Repro (exact commands and environment), and verified Root Cause or Proposal (omit speculation).

## 5. Repository Metadata (`About`, Topics, Website)

- **About description:** 1 concise plain-English sentence (`<= 120` chars, GitHub max 350) that a first-time visitor immediately understands, stating what the repo does and its core outcome or stack. Zero buzzwords, zero emojis, zero em dashes.
- **Topics:** 4-8 specific lowercase kebab-case tags (stack, domain, platform); no filler tags.
- **Website:** Set only a live, verified URL.
- Verify with `gh repo view --json description,homepageUrl,repositoryTopics` after an approved `gh repo edit`.

## 6. Releases, Tags & Changelogs

- Follow SemVer (`vMAJOR.MINOR.PATCH`, or `<pkg>@vMAJOR.MINOR.PATCH` in monorepos matching existing `git tag --list`) and Keep a Changelog sections (`Added`, `Changed`, `Fixed`, `Removed`) derived strictly from commits since the previous tag (`git log <prev-tag>..HEAD`).
- Lead with user-facing changes, omit internal churn, and include exact artifact filenames and SHA256 checksums when shipping binaries.

## 7. Security & Verification Preflight

Before committing or pushing, run `git status -s && git diff --cached --stat`, `python3 <sardine-review-dir>/scripts/preflight-diff.py --repo <repo>`, and `python3 <sardine-prose-dir>/scripts/check-prose.py --readme <edited-docs>` to confirm zero leaked secrets or PII, zero untracked scratch artifacts, zero AI trailers, zero `U+2014` em dashes, and green checks after the final edit.

**Iron Gate:** Never publish external GitHub writes without approval, never add AI co-author trailers, never fabricate verification evidence, and never ship em dashes or AI slop in Git or GitHub text.
