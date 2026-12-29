#!/usr/bin/env python3
"""Upload/schedule an approved render via the YouTube Data API.

Usage: publish.py metadata.json render.mp4 --privacy private
       publish.py metadata.json render.mp4 --run-id <id> --privacy public
       publish.py metadata.json render.mp4 --publish-at 2026-11-10T09:00:00Z
Private-first upload needs no approval. Making a video public or scheduling it is
gated in code: the workflow store (studio-workflow/scripts/state.py) must hold a
valid approval record for the run, or this exits *before* building any upload body
(plan §9). Run id from --run-id, else $STUDIO_RUN_ID, else metadata['run_id'].
OAuth creds via env (CLIENT_SECRETS / YOUTUBE_TOKEN). Never commits credentials.
"""
import json
import os
import sys

# Same store the workflow-state skill writes (studio-workflow/scripts/state.py):
# a JSON map keyed by run id, value {status, approval:{approver,timestamp,decision}}.
STORE = os.environ.get("STUDIO_JOB_STORE", "database/jobs.json")

def load_store():
    if not os.path.exists(STORE):
        return {}
    with open(STORE, encoding="utf-8") as fh:
        return json.load(fh)

def approval_record(run_id):
    """Return the approval record if the run is validly approved, else None.

    Valid = status 'approved' AND a nested approval {approver, timestamp,
    decision:'approved'} — exactly what state.py writes on `approve <run_id> <who>`.
    """
    if not run_id:
        return None
    rec = load_store().get(run_id)
    if not rec:
        return None
    approval = rec.get("approval") or {}
    if (rec.get("status") == "approved"
            and approval.get("decision") == "approved"
            and approval.get("approver") and approval.get("timestamp")):
        return approval
    return None

def enforce_gate(run_id, privacy, publish_at):
    """Refuse public/scheduled publish without an approval record (plan §9).

    Called before build_request_body so a blocked run never constructs an upload.
    Private-first upload is deliberately ungated: it is reversible and is how an
    approved video reaches the channel for review.
    """
    if privacy != "public" and not publish_at:
        return
    if approval_record(run_id):
        return
    who = run_id or "<no run id>"
    raise SystemExit(
        f"REFUSED: {who} has no valid approval record in {STORE}; making a video "
        "public or scheduling it requires explicit human approval (plan §9). "
        f"Record it with: state.py approve {who} <approver>. "
        "Private-first upload needs no approval — re-run with --privacy private.")

def build_request_body(meta, privacy, publish_at=None):
    if "contains_synthetic_media" not in meta:
        raise SystemExit("FAIL: metadata missing contains_synthetic_media — make the "
                         "GenAI-disclosure decision (build-metadata.py) before upload")
    body = {
        "snippet": {
            "title": meta["title"],
            "description": meta.get("description_en") or meta.get("description_hi") or meta.get("description", ""),
            "tags": meta.get("tags", []),
            "categoryId": meta["categoryId"],
            "defaultLanguage": meta.get("defaultLanguage", "en"),
        },
        "status": {
            "privacyStatus": privacy,
            "selfDeclaredMadeForKids": True,
            "containsSyntheticMedia": bool(meta["contains_synthetic_media"]),
        },
    }
    if publish_at:
        body["status"]["publishAt"] = publish_at
    return body

def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    meta = json.load(open(sys.argv[1], encoding="utf-8"))
    render = sys.argv[2]
    args = sys.argv[3:]
    privacy = "private"
    publish_at = None
    run_id = os.environ.get("STUDIO_RUN_ID") or meta.get("run_id")
    for i, a in enumerate(args):
        if a == "--privacy" and i + 1 < len(args):
            privacy = args[i + 1]
        if a == "--publish-at" and i + 1 < len(args):
            publish_at = args[i + 1]
        if a == "--run-id" and i + 1 < len(args):
            run_id = args[i + 1]
    # Gate BEFORE building any request body: no public/schedule without approval.
    enforce_gate(run_id, privacy, publish_at)
    body = build_request_body(meta, privacy, publish_at)
    # Network call is left to google-api-python-client:
    #   youtube.videos().insert(part="snippet,status", body=body, media_body=render)
    print("Would upload with body:")
    print(json.dumps(body, indent=2, ensure_ascii=False))
    print(f"media: {render}")
    if not os.environ.get("YOUTUBE_TOKEN") and not os.environ.get("CLIENT_SECRETS"):
        print("FAIL: no OAuth credentials in env (YOUTUBE_TOKEN/CLIENT_SECRETS)")
        sys.exit(1)
    print("OK: request prepared; record videoId and "
          f"containsSyntheticMedia={body['status']['containsSyntheticMedia']} on success")

if __name__ == "__main__":
    main()
