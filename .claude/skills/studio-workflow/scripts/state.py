#!/usr/bin/env python3
"""Tiny file-backed workflow state store (plan §8 statuses).

Usage:
  state.py open <run_id>
  state.py set <run_id> <status>
  state.py status <run_id>
  state.py approve <run_id> <approver>
"""
import json
import os
import sys
import time

STATUSES = ["idea", "scripted", "storyboarded", "assets_ready", "rendered",
            "qa_pending", "approved", "uploaded", "scheduled/published",
            "awaiting-approval", "failed"]
STORE = os.environ.get("STUDIO_JOB_STORE", "database/jobs.json")

def load():
    if not os.path.exists(STORE):
        return {}
    with open(STORE, encoding="utf-8") as fh:
        return json.load(fh)

def save(db):
    os.makedirs(os.path.dirname(STORE) or ".", exist_ok=True)
    with open(STORE, "w", encoding="utf-8") as fh:
        json.dump(db, fh, indent=2)

def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    cmd, run_id = sys.argv[1], sys.argv[2]
    db = load()
    rec = db.get(run_id, {"run_id": run_id, "retry_count": 0, "history": []})

    if cmd == "open":
        rec["status"] = "idea"
    elif cmd == "set":
        status = sys.argv[3]
        if status not in STATUSES:
            print(f"FAIL: unknown status '{status}'")
            sys.exit(1)
        if status == "approved":
            print("FAIL: use 'approve', which records the human approver")
            sys.exit(1)
        rec["status"] = status
    elif cmd == "approve":
        approver = sys.argv[3] if len(sys.argv) > 3 else None
        if not approver:
            print("FAIL: approve requires an approver name")
            sys.exit(1)
        rec["approval"] = {"approver": approver,
                           "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                                      time.gmtime()),
                           "decision": "approved"}
        rec["status"] = "approved"
    elif cmd == "status":
        print(json.dumps(rec, indent=2))
        return
    else:
        print(f"FAIL: unknown command '{cmd}'")
        sys.exit(1)

    rec.setdefault("history", []).append(
        {"status": rec["status"], "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                                      time.gmtime())})
    db[run_id] = rec
    save(db)
    print(f"OK: {run_id} -> {rec['status']}")

if __name__ == "__main__":
    main()
