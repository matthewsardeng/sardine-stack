---
name: sardine-prose
description: "Formal, anti-slop technical writing standard with strict no-em-dash discipline for documentation, READMEs, RFCs, changelogs, commits, PRs, and user-facing copy."
license: MIT
metadata:
  version: "1.4.0"
---

# Sardine Prose

Write direct, formal, technically exact documentation and project text with zero AI filler and zero em dashes.

## 1. Zero Em-Dash Rule (Strict)

- Never use the Unicode em dash (`U+2014`) anywhere in prose, headings, tables, comments, or commit/PR text.
- Never use the Unicode en dash (`U+2013`) as a clause separator.
- Never use ASCII `--` as a prose dash (ASCII `--` is valid only inside CLI flags, SQL comments, or code).
- Rewrite broken clauses with a period, colon, comma, or parentheses instead.

## 2. Zero AI-Slop Lexicon & Patterns

- **Banned hype and filler words:** `delve`, `tapestry`, `seamless`, `robust`, `comprehensive`, `leverage`, `empower`, `game-changer`, `cutting-edge`, `elevate`, `unlock`, `streamline`, `effortless`, `supercharge`, `revolutionize`. (Banned strictly as marketing hype filler; legitimate domain terms such as statistical *robustness* or financial *leverage* remain allowed.)
- **Banned sentence patterns:**
  - Throat-clearing preambles ("In today's fast-paced...", "It's important to note that...", "In order to...").
  - Contrastive filler ("Not only X, but also Y", "Whether you're X or Y").
  - Redundant closing summaries that repeat what the section already stated.
  - Emoji headings and decorative icon bullets.

## 3. Formal, Direct Technical Voice

- **Active voice and direct imperative:** Write "Run `pnpm test`" rather than "Tests can be run by executing `pnpm test`."
- **Exact technical terminology:** Use the real symbol names, file paths, flags, and protocol terms from the codebase. Never substitute vague abstractions.
- **One idea per sentence:** Keep sentences short and scannable. Front-load the conclusion or action (BLUF).
- **Sentence-case headings:** Use sentence case for section titles.
- **Structured over prose walls:** Prefer compact bullet lists or tables over multi-sentence paragraphs when enumerating options, steps, or comparisons.
- **Audience Register:** Match vocabulary to the reader without losing accuracy:
  - *User-Facing Layman Register* (README intros, capability lists, release highlights, demo hooks, repo `About`, user guides): write straightforward, everyday English with zero jargon stacks so any first-time reader grasps value immediately.
  - *Engineering Spec Register* (architecture docs, RFCs, API references, code docstrings, PRs): preserve exact codebase symbol names, flags, types, and protocol terminology.
- **Grounded claims only:** Every feature, requirement, metric, or behavior must match verified code or observed output. Never invent benchmarks or capabilities.

## 4. Polish & Fact-Check Workflow

1. Read the draft alongside the real codebase (manifests, CLI flags, docs, and source).
2. Verify every technical claim, file path, flag, command, and version against the repo.
3. Cut filler phrases, hype adjectives, and redundant caveats.
4. Replace every em dash or prose dash with clean punctuation (period, colon, comma, or parentheses).
5. Run the bundled prose, comment, and link checker (resolving `<sardine-prose-dir>` from this skill's installed directory) before finishing:
   ```bash
   python3 <sardine-prose-dir>/scripts/check-prose.py --readme <edited-docs-or-dir>
   python3 <sardine-prose-dir>/scripts/check-prose.py --code <edited-source-files>
   ```
   See [scripts/check-prose.py](scripts/check-prose.py).

**Iron Gate:** Never ship unverified technical claims, AI filler vocabulary, or em dashes in authored prose.
