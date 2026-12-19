#!/usr/bin/env python3
"""Validate a single-clock timeline.json for structural, continuity, and cue bounds."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def get_num(obj: dict, *keys: str) -> float | None:
    for key in keys:
        val = obj.get(key)
        if isinstance(val, (int, float)):
            return float(val)
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a motion timeline.json file.")
    parser.add_argument("timeline", help="Path to timeline.json")
    parser.add_argument(
        "--max-hold",
        type=float,
        default=3.5,
        help="Warn when a scene exceeds this duration (seconds) without declared inner motion",
    )
    args = parser.parse_args()

    path = Path(args.timeline)
    if not path.is_file():
        print(f"[ERROR] timeline file not found: {path}", file=sys.stderr)
        return 1

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[ERROR] failed to parse JSON: {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    warnings: list[str] = []

    fmt = data.get("format") if isinstance(data.get("format"), dict) else {}
    total_dur = get_num(fmt, "durationSec", "duration")
    if total_dur is None:
        total_dur = get_num(data, "durationSec", "duration")
    if total_dur is None or total_dur <= 0:
        errors.append("missing or non-positive root duration (format.durationSec or durationSec)")
        total_dur = 0.0

    scenes = data.get("scenes")
    if not isinstance(scenes, list) or len(scenes) == 0:
        errors.append("missing or empty scenes[] array")
        scenes = []

    parsed_scenes: list[tuple[str, float, float, float, dict]] = []
    for idx, scene in enumerate(scenes):
        if not isinstance(scene, dict):
            errors.append(f"scenes[{idx}] is not an object")
            continue
        sid = str(scene.get("id") or f"scene-{idx}")
        start = get_num(scene, "startSec", "start")
        end = get_num(scene, "endSec", "end")
        dur = get_num(scene, "durationSec", "duration")

        if start is None and end is not None and dur is not None:
            start = end - dur
        if end is None and start is not None and dur is not None:
            end = start + dur
        if dur is None and start is not None and end is not None:
            dur = end - start

        if start is None or end is None or dur is None:
            errors.append(f"{sid}: missing startSec/endSec/durationSec")
            continue
        if dur <= 0:
            errors.append(f"{sid}: durationSec must be > 0 (got {dur})")
        if abs((end - start) - dur) > 0.01:
            errors.append(f"{sid}: endSec - startSec ({end - start:.3f}) != durationSec ({dur:.3f})")

        parsed_scenes.append((sid, start, end, dur, scene))

        beats = scene.get("beats")
        has_motion = bool(
            scene.get("hasMotion")
            or scene.get("cameraMove")
            or scene.get("clips")
            or (isinstance(beats, list) and len(beats) >= 2)
        )
        if dur > args.max_hold and not has_motion:
            warnings.append(
                f"{sid}: duration {dur:.2f}s exceeds {args.max_hold:.2f}s without declared beats/clips/motion"
            )

        for cue_idx, cue in enumerate(scene.get("cues") or []):
            if not isinstance(cue, dict):
                continue
            cid = str(cue.get("id") or f"{sid}:cue-{cue_idx}")
            t = get_num(cue, "timeSec", "startSec", "time")
            t_end = get_num(cue, "endSec")
            if t is not None and (t < -0.001 or (total_dur > 0 and t > total_dur + 0.001)):
                errors.append(f"{cid}: timestamp {t:.3f}s outside [0, {total_dur:.3f}]")
            if t_end is not None and (t_end < -0.001 or (total_dur > 0 and t_end > total_dur + 0.001)):
                errors.append(f"{cid}: endSec {t_end:.3f}s outside [0, {total_dur:.3f}]")

    parsed_scenes.sort(key=lambda item: item[1])
    if parsed_scenes:
        if abs(parsed_scenes[0][1]) > 0.05:
            errors.append(f"first scene {parsed_scenes[0][0]} starts at {parsed_scenes[0][1]:.3f}s (expected 0.0s)")
        for prev, curr in zip(parsed_scenes, parsed_scenes[1:]):
            gap = curr[1] - prev[2]
            if gap < -0.01:
                errors.append(f"overlap between {prev[0]} (ends {prev[2]:.3f}s) and {curr[0]} (starts {curr[1]:.3f}s)")
            elif gap > 0.01:
                errors.append(f"gap of {gap:.3f}s between {prev[0]} and {curr[0]}")
        last_end = parsed_scenes[-1][2]
        if total_dur > 0 and abs(last_end - total_dur) > 0.05:
            errors.append(f"last scene ends at {last_end:.3f}s != root duration {total_dur:.3f}s")

    for cue_idx, cue in enumerate(data.get("cues") or []):
        if not isinstance(cue, dict):
            continue
        cid = str(cue.get("id") or f"root:cue-{cue_idx}")
        t = get_num(cue, "timeSec", "startSec", "time")
        if t is not None and (t < -0.001 or (total_dur > 0 and t > total_dur + 0.001)):
            errors.append(f"{cid}: timestamp {t:.3f}s outside [0, {total_dur:.3f}]")

    for err in errors:
        print(f"[ERROR] {err}")
    for warn in warnings:
        print(f"[WARN] {warn}")

    if errors:
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1

    print(
        f"PASS: {len(parsed_scenes)} scene(s), {total_dur:.2f}s total, 0 error(s), {len(warnings)} warning(s)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
