---
name: sardine-catchup
description: "Trigger ONLY when the user says 'catch up', 'catch me up', or /sardine-catchup. Recovers unsettled work across past chats, notes, roadmaps, and git/PRs."
license: MIT
metadata:
  version: "1.0.0"
---

# Sardine Catchup (v1.0.0)

Recover unsettled threads from past conversations, open notes, roadmaps, and git branches in one fast read-only pass, returning a scannable 15-second ELI5 brief. **Trigger ONLY on explicit user request (`catch up`, `catch me up`, or `/sardine-catchup`).**

## 1. One-Command Read-Only Scan

Run from the active workspace (add `--with-gh` when checking open GitHub PRs):
```bash
python3 <skill-dir>/scripts/scan-unsettled.py --workspace "<cwd>" [--with-gh]
```
The script reads in bounded context:
- Open `- [ ]` items in `~/.agents/skills/notes/notes.md`.
- Dirty worktrees, unpushed commits, feature branches, `.antigravity/state.md`, and non-done `state.json` milestones (plus open PRs with `--with-gh`).
- The last 8 non-current chats from `~/.gemini/antigravity/brain/*/.system_generated/logs/transcript.jsonl` (topic + final snippet only; if `ANTIGRAVITY_LS_ADDRESS` is available and needed, inspect titles with `ConversationService/ListConversations`).

If a specific chat looks unsettled, read only the last 20 lines of its `transcript.jsonl` (never dump the whole transcript).

## 2. Classify: `CONTINUE` vs `DROP`

- **`DROP`:** Only when clear evidence shows the PR is merged/closed or the goal is already shipped/obsoleted on `main`.
- **`CONTINUE`:** Unfinished edits, open PRs, unpushed commits, pending milestones, or unanswered follow-ups. Note base-branch drift before suggesting a rebase.
- **Safety gate:** Never close PRs, delete branches, force-push, rebase, or merge without explicit user confirmation in this chat.

## 3. 15-Second ELI5 Output

```markdown
### Unsettled from recent chats & notes
- [Topic](conversation://<id>): <1-line pending item or open question>
- Note: <open `- [ ]` item>

### Active repos & open PRs
- **`<repo>` (`<branch>`):** `CONTINUE` | `DROP` (<dirty/ahead/PR status in plain words>)

### Recommended next step
<One concrete action, recommendation first.>
```

**Iron Gate:** Read-only by default. Never load full transcripts, never invent status from memory, and never run destructive git/PR actions without approval.
