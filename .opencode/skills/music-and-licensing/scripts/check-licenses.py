#!/usr/bin/env python3
"""Validate license-records.json. Exits 0 if every asset has documented rights."""
import json
import sys

LICENSE_TYPES = {"original", "CC0", "public-domain", "CC-BY",
                 "library-royalty-free"}

def main():
    if len(sys.argv) < 2:
        print("usage: check-licenses.py license-records.json")
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    assets = data.get("assets", [])
    if not assets:
        print("FAIL: no assets with license records")
        sys.exit(1)
    problems = []
    for a in assets:
        name = a.get("asset", "<unknown>")
        lt = a.get("license_type")
        if lt not in LICENSE_TYPES:
            problems.append(f"{name}: license_type '{lt}' not recognised")
            continue
        if lt not in ("original", "CC0", "public-domain") and not a.get("license_url"):
            problems.append(f"{name}: type {lt} needs a license_url")
        if lt == "CC-BY" and not a.get("attribution_text"):
            problems.append(f"{name}: CC-BY needs attribution_text")
    if problems:
        print("FAIL: undocumented rights for asset(s):")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print(f"OK: {len(assets)} assets documented")

if __name__ == "__main__":
    main()
