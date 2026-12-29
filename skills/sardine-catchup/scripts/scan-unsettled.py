#!/usr/bin/env python3
"""Read-only recovery scanner for sardine-catchup.

Collects unsettled work in one bounded pass:
1. Open items in ~/.agents/skills/notes/notes.md.
2. Active .antigravity/state.md files and non-done milestones in state.json.
3. Dirty git repos, unpushed commits, and optional open PRs (--with-gh).
4. Recent Antigravity chat summaries (bounded tail/head snippets from transcript.jsonl).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any

NOTES_PATH = Path.home() / ".agents" / "skills" / "notes" / "notes.md"
BRAIN_DIR = Path.home() / ".gemini" / "antigravity" / "brain"


def clip(text: str, limit: int = 160) -> str:
    clean = re.sub(r"\s+", " ", text).strip()
    if len(clean) <= limit:
        return clean
    return clean[: limit - 3] + "..."


def run_git(repo: Path, *args: str) -> str:
    try:
        res = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            text=True,
            timeout=3,
        )
        return res.stdout.strip() if res.returncode == 0 else ""
    except (subprocess.SubprocessError, OSError):
        return ""


def scan_notes() -> list[str]:
    if not NOTES_PATH.is_file():
        return []
    out = []
    for line in NOTES_PATH.read_text(encoding="utf-8", errors="replace").splitlines():
        if re.match(r"^\s*-\s*\[\s\]\s+", line):
            out.append(clip(re.sub(r"^\s*-\s*\[\s\]\s+", "", line), 180))
    return out


def discover_repos(workspace: Path) -> list[Path]:
    if (workspace / ".git").exists():
        return [workspace]
    repos = []
    if workspace.is_dir():
        for child in sorted(workspace.iterdir()):
            if child.is_dir() and not child.name.startswith(".") and (child / ".git").exists():
                repos.append(child)
    return repos


def scan_repos(workspace: Path, with_gh: bool) -> list[dict[str, Any]]:
    results = []
    for repo in discover_repos(workspace):
        status = run_git(repo, "status", "-sb")
        if not status:
            continue
        lines = status.splitlines()
        branch_line = lines[0].lstrip("#").strip() if lines else ""
        dirty_count = max(0, len(lines) - 1)
        ahead = 0
        m = re.search(r"ahead\s+(\d+)", branch_line)
        if m:
            ahead = int(m.group(1))
        on_branch = not re.match(r"^(main|master)\b", branch_line)

        pending_milestones = []
        state_json = repo / "docs" / "roadmap" / "state.json"
        if state_json.is_file():
            try:
                data = json.loads(state_json.read_text(encoding="utf-8"))
                for ms in data.get("milestones", []):
                    if ms.get("status") != "done":
                        pending_milestones.append(f"{ms.get('id')}:{ms.get('status')}")
            except (json.JSONDecodeError, OSError):
                pass

        state_md = repo / ".antigravity" / "state.md"
        has_state_md = state_md.is_file()

        prs = []
        if with_gh and (on_branch or dirty_count > 0 or ahead > 0 or pending_milestones):
            try:
                res = subprocess.run(
                    ["gh", "pr", "list", "--state", "open", "--json", "number,title,isDraft,headRefName"],
                    cwd=str(repo),
                    capture_output=True,
                    text=True,
                    timeout=5,
                )
                if res.returncode == 0 and res.stdout.strip():
                    prs = json.loads(res.stdout)
            except (subprocess.SubprocessError, json.JSONDecodeError, OSError):
                pass

        if dirty_count > 0 or ahead > 0 or on_branch or pending_milestones or prs:
            results.append(
                {
                    "name": repo.name,
                    "branch": branch_line,
                    "dirty": dirty_count,
                    "ahead": ahead,
                    "pending_milestones": pending_milestones[:5],
                    "has_state_md": has_state_md,
                    "open_prs": prs,
                }
            )
    return results


def scan_recent_chats(max_chats: int) -> list[dict[str, str]]:
    if not BRAIN_DIR.is_dir():
        return []
    current_id = os.environ.get("ANTIGRAVITY_CONVERSATION_ID", "")
    candidates = []
    for d in BRAIN_DIR.iterdir():
        if not d.is_dir() or d.name == "tempmediaStorage" or d.name == current_id:
            continue
        log = d / ".system_generated" / "logs" / "transcript.jsonl"
        if log.is_file():
            candidates.append((log.stat().st_mtime, d.name, log))
    candidates.sort(reverse=True)

    chats = []
    for mtime, cid, log in candidates:
        if len(chats) >= max_chats:
            break
        first_user = ""
        last_user = ""
        last_agent = ""
        try:
            with log.open("r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    try:
                        rec = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    rec_type = str(rec.get("type", "")).upper()
                    role = str(rec.get("role", "")).lower()
                    content = str(rec.get("content") or rec.get("response") or rec.get("text") or "")
                    if not content.strip():
                        continue
                    if rec_type == "USER_INPUT" or "user" in role:
                        m = re.search(r"<USER_REQUEST>(.*?)</USER_REQUEST>", content, re.S)
                        user_text = m.group(1) if m else content
                        if not first_user:
                            first_user = clip(user_text, 120)
                        last_user = clip(user_text, 120)
                    elif rec_type == "PLANNER_RESPONSE" or "assistant" in role or "model" in role:
                        last_agent = clip(content, 140)
        except OSError:
            continue
        if not first_user:
            continue
        ts = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M")
        chats.append(
            {
                "id": cid,
                "updated": ts,
                "topic": first_user,
                "last_user": last_user,
                "last_agent": last_agent,
            }
        )
    return chats


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan unsettled work across notes, repos, and recent chats.")
    parser.add_argument("--workspace", default=os.getcwd(), help="Workspace or repo path to scan")
    parser.add_argument("--max-chats", type=int, default=8, help="Maximum recent conversations to summarize")
    parser.add_argument("--with-gh", action="store_true", help="Also query open PRs via gh CLI")
    parser.add_argument("--skip-gh", action="store_true", help="Compatibility flag (gh off by default)")
    args = parser.parse_args()

    ws = Path(args.workspace).resolve()
    notes = scan_notes()
    repos = scan_repos(ws, with_gh=args.with_gh and not args.skip_gh)
    chats = scan_recent_chats(max(0, args.max_chats))

    print(f"=== OPEN NOTES ({len(notes)}) ===")
    for n in notes:
        print(f"  - {n}")
    if not notes:
        print("  (none)")

    print(f"\n=== ACTIVE REPOS ({len(repos)}) ===")
    for r in repos:
        bits = [r["branch"]]
        if r["dirty"]:
            bits.append(f"dirty={r['dirty']}")
        if r["ahead"]:
            bits.append(f"ahead={r['ahead']}")
        if r["pending_milestones"]:
            bits.append("ms=" + ",".join(r["pending_milestones"]))
        if r["has_state_md"]:
            bits.append("state.md")
        print(f"  - {r['name']}: " + " | ".join(bits))
        for pr in r["open_prs"]:
            draft = " [DRAFT]" if pr.get("isDraft") else ""
            print(f"      PR #{pr['number']}{draft}: {pr['title']} ({pr['headRefName']})")
    if not repos:
        print("  (none)")

    print(f"\n=== RECENT CHATS ({len(chats)}) ===")
    for c in chats:
        print(f"  - [{c['updated']}] conversation://{c['id']}")
        print(f"      topic: {c['topic']}")
        if c["last_agent"]:
            print(f"      last:  {c['last_agent']}")
    if not chats:
        print("  (none)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
