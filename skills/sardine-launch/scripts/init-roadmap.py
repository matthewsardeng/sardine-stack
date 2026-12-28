#!/usr/bin/env python3
"""Bootstrap a sardine-launch project roadmap deterministically from JSON spec.

Generates:
- docs/roadmap/state.json
- docs/roadmap/LOOP_PROMPT.md
- .antigravity/state.md (<= 25 lines)
- docs/milestones/M<k>-<slug>.md cards

Automatically runs validate-roadmap.py after writing files so schema errors,
cycles, or parallel files_owned overlaps fail immediately.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "milestone"


def build_loop_prompt(root: Path, path_preflight: str) -> str:
    path_note = f" (prepend `{path_preflight}` to PATH when running shell commands)" if path_preflight else ""
    return f"""# Universal Loop Prompt

Copy and paste this exact block into a fresh chat inside `{root}` to execute one milestone per session.

```text
Read `AGENTS.md`, `docs/roadmap/state.json`, and `.antigravity/state.md`. Follow `sardine-mode` (plus any phase skill listed in the selected milestone card).
Active Project: `{root}`{path_note}.

Execute STRICTLY ONE milestone in this session:
1. Inspect `docs/roadmap/state.json` and select the FIRST milestone whose `status` is `"in_progress"` or `"pending"` AND whose `depends_on` milestones are all `"done"` (if `track=<name>` is appended, filter to that track). If all are `"done"`, report DONE and stop.
2. Read the selected milestone card (`card` path in `state.json`), frozen contracts, and `storyboard` (when present for UI milestones). Work on the card's dedicated feature branch (never push directly to `main`).
3. Strictly respect `files_owned`. Implement cleanly using vertical-slice TDD (`sardine-mode`) and formal comments only (zero narration slop, zero U+2014 em dashes).
4. Circuit breaker: if the session exceeds ~25-30 turns or hits Strike-2 on one assumption, STOP, keep status `"in_progress"`, update `.antigravity/state.md` (<= 35 lines), commit WIP locally, and hand off to a fresh chat.
5. Run an Overlooked-Bug Sweep (races, leaks, offline/permission errors, path quirks, security, perf), execute exact `verify_cmd` fresh after the final edit, and run `sardine-review` Mode C preflight.
6. Update ONLY this milestone in `docs/roadmap/state.json` (`status: "done"`, `completed_at`, `commit`, `verification_note`), check it off in `docs/PLAN.md`, and rewrite `.antigravity/state.md` (<= 35 lines).
7. Commit atomically (Conventional Commit, zero AI trailers), push, and open a Draft PR (`gh pr create --draft`) with Summary and exact Verification output.
8. STOP and return a <= 15-line summary (what passed, Draft PR URL, next milestone + model tier).
```
"""


def build_card(root: Path, m: dict[str, Any], path_preflight: str, storyboard: str) -> str:
    owned_lines = "\n".join(f"- `{p}`" for p in m["files_owned"])
    skills = ", ".join(f"`{s}`" for s in m.get("skills", ["sardine-mode"]))
    sb_line = f"\n- `{storyboard}`" if storyboard else ""
    deps = ", ".join(f"`{d}`" for d in m.get("depends_on", [])) or "None"
    preflight_line = f"`{path_preflight}`" if path_preflight else "System default"
    return f"""# {m["id"]}: {m["title"]}

## Kickoff Header
- **Locked Project Root:** `{root}`
- **Model Tier:** `{m["model_tier"]}`
- **Track:** `{m["track"]}`
- **Branch:** `{m["branch"]}`
- **Depends On:** {deps}
- **Active Skills:** {skills}
- **Shell PATH Preflight:** {preflight_line}

## Read First
- `docs/roadmap/state.json`
- `.antigravity/state.md`
- `AGENTS.md`
- `docs/PLAN.md`{sb_line}

## Goal & Observable Outcome
{m.get("goal", f"Deliver vertical slice for {m['title']} with passing verification at the public seam.")}

## Files Owned (Scope Boundary)
{owned_lines}

## Verification Commands (Run Fresh After Final Edit)
```bash
{m["verify_cmd"]}
```

## Exit Gate
1. Overlooked-Bug Sweep passed and `verify_cmd` green after final edit.
2. `sardine-review` Mode C preflight passed (zero secrets, zero scratch files, zero em dashes).
3. Update ONLY `{m["id"]}` to `"done"` in `docs/roadmap/state.json`, check off `docs/PLAN.md`, rewrite `.antigravity/state.md` (<= 35 lines).
4. Push `{m["branch"]}` and open a Draft PR (`gh pr create --draft`).
5. STOP with a <= 15-line summary.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize sardine-launch roadmap files from JSON spec.")
    parser.add_argument("--root", required=True, help="Target project root directory")
    parser.add_argument("--spec", required=True, help="Path to JSON spec file or '-' for stdin")
    parser.add_argument("--force", action="store_true", help="Overwrite existing generated roadmap files")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    raw = sys.stdin.read() if args.spec == "-" else Path(args.spec).read_text(encoding="utf-8")
    spec: dict[str, Any] = json.loads(raw)

    project = str(spec["project"]).strip()
    path_preflight = str(spec.get("path_preflight", "")).strip()
    has_ui = bool(spec.get("has_ui", False))
    storyboard = str(spec.get("storyboard", "")).strip()
    milestones_in = spec.get("milestones", [])
    if not isinstance(milestones_in, list) or not milestones_in:
        print("Error: spec 'milestones' must be a non-empty list", file=sys.stderr)
        return 2

    roadmap_dir = root / "docs" / "roadmap"
    milestones_dir = root / "docs" / "milestones"
    ag_dir = root / ".antigravity"
    for d in (roadmap_dir, milestones_dir, ag_dir):
        d.mkdir(parents=True, exist_ok=True)

    state_milestones = []
    for idx, item in enumerate(milestones_in, 1):
        mid = str(item.get("id") or f"M{idx}")
        title = str(item["title"]).strip()
        slug = slugify(title)
        card_rel = str(item.get("card") or f"docs/milestones/{mid}-{slug}.md")
        branch = str(item.get("branch") or f"feat/{mid.lower()}-{slug}")
        entry = {
            "id": mid,
            "title": title,
            "phase": item.get("phase", "A"),
            "track": item.get("track", "foundation"),
            "status": item.get("status", "pending"),
            "depends_on": item.get("depends_on", []),
            "branch": branch,
            "model_tier": item.get("model_tier", "planner-executor"),
            "files_owned": item["files_owned"],
            "card": card_rel,
            "verify_cmd": item["verify_cmd"],
            "commit": None,
            "completed_at": None,
            "verification_note": None,
        }
        state_milestones.append(entry)

        card_path = root / card_rel
        card_path.parent.mkdir(parents=True, exist_ok=True)
        if args.force or not card_path.exists():
            card_path.write_text(build_card(root, {**item, **entry}, path_preflight, storyboard), encoding="utf-8")

    state_obj: dict[str, Any] = {
        "schema_version": 1,
        "project": project,
        "license": spec.get("license", "MIT"),
        "has_ui": has_ui,
        "milestones": state_milestones,
    }
    if storyboard:
        state_obj["storyboard"] = storyboard

    state_path = roadmap_dir / "state.json"
    loop_path = roadmap_dir / "LOOP_PROMPT.md"
    ag_state_path = ag_dir / "state.md"

    if args.force or not state_path.exists():
        state_path.write_text(json.dumps(state_obj, indent=2) + "\n", encoding="utf-8")
    if args.force or not loop_path.exists():
        loop_path.write_text(build_loop_prompt(root, path_preflight), encoding="utf-8")
    if args.force or not ag_state_path.exists():
        first = state_milestones[0]
        ag_state_path.write_text(
            f"# {project} Session State\n\n"
            f"- **Branch:** `main`\n"
            f"- **Next Milestone:** `{first['id']}` ({first['title']})\n"
            f"- **Model Tier:** `{first['model_tier']}`\n"
            f"- **Status:** Ready to start\n",
            encoding="utf-8",
        )

    validator = Path(__file__).resolve().parent / "validate-roadmap.py"
    res = subprocess.run([sys.executable, str(validator), str(root)], capture_output=True, text=True)
    if res.returncode != 0:
        sys.stderr.write(res.stderr or res.stdout)
        return res.returncode

    print(f"Bootstrapped {project} ({len(state_milestones)} milestones) in {root}")
    print(res.stdout.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
