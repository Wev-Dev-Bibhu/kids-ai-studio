#!/usr/bin/env python3
"""Validate a storyboard against the plan §8 contract and the script target.

Usage: validate-storyboard.py storyboard.json [script-en.json]
Exits 0 on pass, 1 with a precise message on the first failure.
"""
import json
import sys

TRANSITIONS = {"cut", "fade", "xfade"}

def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        fail("usage: validate-storyboard.py storyboard.json [script-en.json]")
    with open(sys.argv[1], encoding="utf-8") as fh:
        sb = json.load(fh)
    scenes = sb.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        fail("storyboard has no non-empty 'scenes' list")

    seen = set()
    total = 0.0
    for i, sc in enumerate(scenes):
        sid = sc.get("scene_id")
        if not sid:
            fail(f"scene[{i}] missing scene_id")
        if sid in seen:
            fail(f"duplicate scene_id {sid}")
        seen.add(sid)
        dur = sc.get("duration_seconds")
        if not isinstance(dur, (int, float)) or dur <= 0:
            fail(f"{sid}: duration_seconds must be > 0")
        total += dur
        if not sc.get("characters"):
            fail(f"{sid}: characters[] is empty")
        na = sc.get("narration") or {}
        if not na.get("en") or not na.get("hi"):
            fail(f"{sid}: narration must have non-empty en and hi")
        tr = sc.get("transition", "cut")
        if tr not in TRANSITIONS:
            fail(f"{sid}: transition '{tr}' not in {sorted(TRANSITIONS)}")

    print(f"OK: {len(scenes)} scenes, total {total:.1f}s")

    if len(sys.argv) > 2:
        with open(sys.argv[2], encoding="utf-8") as fh:
            script = json.load(fh)
        target = script.get("target_minutes")
        if target:
            want = float(target) * 60.0
            if abs(total - want) > 0.10 * want:
                fail(
                    f"duration sum {total:.1f}s outside +/-10% of target "
                    f"{want:.0f}s ({target} min)"
                )
            print(f"OK: duration within 10% of {target} min target")

if __name__ == "__main__":
    main()
