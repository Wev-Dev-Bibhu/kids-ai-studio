#!/usr/bin/env python3
"""Assert the required background rhyming song is present and licensed.

Usage:
  check-rhyming-song.py <asset-manifest.json> [--licenses license-records.json]

Finds the assets/music/* entry that is the rhyming-song bed and requires that:
  (1) its file exists on disk (relative to the manifest's directory);
  (2) it carries a license record (inline on the entry, or in license-records.json);
  (3) if the manifest states ducking, it is flagged as mixed under the narration.
Prints PASS/FAIL and exits non-zero on failure.
"""
import argparse
import json
import os
import sys

SONG_HINTS = ("rhym", "song")


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def asset_path(entry):
    return entry.get("asset") or entry.get("path") or ""


def iter_entries(manifest):
    """Yield (list_key, entry) for every dict that names an asset/path."""
    for key, val in manifest.items():
        if isinstance(val, list):
            for e in val:
                if isinstance(e, dict) and ("asset" in e or "path" in e):
                    yield key, e


def is_rhyming_song(entry):
    path = asset_path(entry).lower()
    role = str(entry.get("role", "")).lower()
    if not path.startswith("assets/music/"):
        return False
    named = any(h in path or h in role for h in SONG_HINTS)
    return named or entry.get("rhyming_song") is True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest")
    ap.add_argument("--licenses", default=None,
                    help="license-records.json (default: sibling of the manifest)")
    args = ap.parse_args()

    manifest = load_json(args.manifest)
    root = os.path.dirname(os.path.abspath(args.manifest))

    lic_path = args.licenses or os.path.join(root, "license-records.json")
    lic_by_asset = {}
    if os.path.exists(lic_path):
        for a in load_json(lic_path).get("assets", []):
            lic_by_asset[a.get("asset")] = a

    songs = [e for _k, e in iter_entries(manifest) if is_rhyming_song(e)]
    problems = []
    if not songs:
        problems.append("no assets/music/* entry is named as the rhyming song "
                        "(assets/music/rhyming-song-bed.wav expected)")
    for entry in songs:
        path = asset_path(entry)
        if not os.path.isfile(os.path.join(root, path)):
            problems.append("%s: file not found on disk" % path)
        rec = entry.get("license_record") or lic_by_asset.get(path)
        if not rec or not rec.get("license_type"):
            problems.append("%s: missing license record" % path)
        if entry.get("ducked_under_narration") is False:
            problems.append("%s: not mixed under the narration" % path)

    if problems:
        print("FAIL: background rhyming song not satisfied:")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print("PASS: background rhyming song present and licensed (%d bed(s))" % len(songs))


if __name__ == "__main__":
    main()
