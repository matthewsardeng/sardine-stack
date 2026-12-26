#!/usr/bin/env python3
"""Validate a sardine-launch project roadmap (docs/roadmap/state.json).

Zero-dependency deterministic checker verifying:
1. Required top-level fields and milestone schema integrity.
2. All referenced milestone cards and docs/roadmap/LOOP_PROMPT.md exist.
3. Dependency graph (depends_on) references valid IDs and has no cycles.
4. Parallel-safe milestones that can run concurrently have ZERO overlapping files_owned.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

VALID_STATUSES = {"pending", "in_progress", "done", "blocked"}
VALID_MODEL_TIERS = {"deep-reasoning", "planner-executor", "visual-fast"}
REQUIRED_MILESTONE_FIELDS = (
    "id",
    "title",
    "phase",
    "track",
    "status",
    "depends_on",
    "branch",
    "model_tier",
    "files_owned",
    "card",
    "verify_cmd",
)


def normalize_pattern(pattern: str) -> str:
    cleaned = pattern.strip().lstrip("./")
    while cleaned.endswith("/**") or cleaned.endswith("/*") or cleaned.endswith("/"):
        if cleaned.endswith("/**"):
            cleaned = cleaned[:-3]
        elif cleaned.endswith("/*"):
            cleaned = cleaned[:-2]
        else:
            cleaned = cleaned[:-1]
    return cleaned


def paths_overlap(a: str, b: str) -> bool:
    na = normalize_pattern(a)
    nb = normalize_pattern(b)
    if not na or not nb:
        return True
    if na == nb:
        return True
    return na.startswith(nb + "/") or nb.startswith(na + "/")


def is_ancestor(target: str, candidate_ancestor: str, deps_map: dict[str, list[str]]) -> bool:
    visited: set[str] = set()
    stack = list(deps_map.get(target, []))
    while stack:
        cur = stack.pop()
        if cur == candidate_ancestor:
            return True
        if cur not in visited:
            visited.add(cur)
            stack.extend(deps_map.get(cur, []))
    return False


def detect_cycle(deps_map: dict[str, list[str]]) -> list[str] | None:
    state: dict[str, int] = {}
    path: list[str] = []

    def dfs(node: str) -> list[str] | None:
        state[node] = 1
        path.append(node)
        for nxt in deps_map.get(node, []):
            if nxt not in deps_map:
                continue
            if state.get(nxt, 0) == 1:
                idx = path.index(nxt)
                return path[idx:] + [nxt]
            if state.get(nxt, 0) == 0:
                cyc = dfs(nxt)
                if cyc:
                    return cyc
        path.pop()
        state[node] = 2
        return None

    for n in deps_map:
        if state.get(n, 0) == 0:
            cyc = dfs(n)
            if cyc:
                return cyc
    return None


def validate_project(project_root: Path) -> list[str]:
    errors: list[str] = []
    state_path = project_root / "docs" / "roadmap" / "state.json"
    loop_prompt_path = project_root / "docs" / "roadmap" / "LOOP_PROMPT.md"

    if not state_path.is_file():
        return [f"Missing required state file: {state_path}"]
    if not loop_prompt_path.is_file():
        errors.append(f"Missing required Universal Loop Prompt: {loop_prompt_path}")

    try:
        data: dict[str, Any] = json.loads(state_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {state_path}: {exc}"]

    for key in ("project", "schema_version", "milestones"):
        if key not in data:
            errors.append(f"state.json missing top-level key '{key}'")

    if data.get("has_ui") is True:
        sb = data.get("storyboard")
        if not isinstance(sb, str) or not sb.strip():
            errors.append("state.json has 'has_ui': true but is missing a 'storyboard' path")
        elif not (project_root / sb).is_file():
            errors.append(f"Storyboard file not found at {project_root / sb}")

    milestones = data.get("milestones")
    if not isinstance(milestones, list) or not milestones:
        errors.append("state.json 'milestones' must be a non-empty list")
        return errors

    ids: set[str] = set()
    deps_map: dict[str, list[str]] = {}
    by_id: dict[str, dict[str, Any]] = {}

    for idx, m in enumerate(milestones):
        if not isinstance(m, dict):
            errors.append(f"Milestone at index {idx} must be an object")
            continue

        mid = str(m.get("id", f"<index:{idx}>"))
        for field in REQUIRED_MILESTONE_FIELDS:
            if field not in m:
                errors.append(f"Milestone {mid}: missing required field '{field}'")

        if mid in ids:
            errors.append(f"Duplicate milestone id '{mid}'")
        ids.add(mid)
        by_id[mid] = m

        status = m.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"Milestone {mid}: invalid status '{status}' (expected one of {sorted(VALID_STATUSES)})")

        tier = m.get("model_tier")
        if tier not in VALID_MODEL_TIERS:
            errors.append(
                f"Milestone {mid}: invalid model_tier '{tier}' (expected one of {sorted(VALID_MODEL_TIERS)})"
            )

        deps = m.get("depends_on", [])
        if not isinstance(deps, list) or not all(isinstance(d, str) for d in deps):
            errors.append(f"Milestone {mid}: 'depends_on' must be a list of milestone IDs")
            deps_map[mid] = []
        else:
            deps_map[mid] = deps

        owned = m.get("files_owned")
        if not isinstance(owned, list) or not owned or not all(isinstance(p, str) and p.strip() for p in owned):
            errors.append(f"Milestone {mid}: 'files_owned' must be a non-empty list of path strings")

        card = m.get("card")
        if isinstance(card, str):
            card_path = project_root / card
            if not card_path.is_file():
                errors.append(f"Milestone {mid}: card file not found at {card_path}")
        else:
            errors.append(f"Milestone {mid}: 'card' must be a relative path string")

        branch = m.get("branch")
        if not isinstance(branch, str) or branch in ("main", "master") or not branch.strip():
            errors.append(f"Milestone {mid}: 'branch' must be a non-empty feature branch (never main/master)")

    for mid, deps in deps_map.items():
        for dep in deps:
            if dep not in ids:
                errors.append(f"Milestone {mid}: unknown dependency '{dep}'")

    cycle = detect_cycle(deps_map)
    if cycle:
        errors.append(f"Dependency cycle detected: {' -> '.join(cycle)}")

    id_list = list(by_id.keys())
    for i in range(len(id_list)):
        for j in range(i + 1, len(id_list)):
            a_id, b_id = id_list[i], id_list[j]
            if is_ancestor(a_id, b_id, deps_map) or is_ancestor(b_id, a_id, deps_map):
                continue
            a_owned = by_id[a_id].get("files_owned", [])
            b_owned = by_id[b_id].get("files_owned", [])
            for pa in a_owned:
                for pb in b_owned:
                    if paths_overlap(pa, pb):
                        errors.append(
                            f"Parallel overlap between {a_id} ('{pa}') and {b_id} ('{pb}'): "
                            f"concurrent milestones must own disjoint files or declare depends_on"
                        )

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate-roadmap.py <project-root>", file=sys.stderr)
        return 2

    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        print(f"Error: project root is not a directory: {root}", file=sys.stderr)
        return 2

    errors = validate_project(root)
    if errors:
        print(f"INVALID ROADMAP ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    state_data = json.loads((root / "docs" / "roadmap" / "state.json").read_text(encoding="utf-8"))
    milestones = state_data["milestones"]
    done_count = sum(1 for m in milestones if m["status"] == "done")
    print(f"OK: {state_data['project']} roadmap valid ({len(milestones)} milestones, {done_count} done, 0 parallel overlaps)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
