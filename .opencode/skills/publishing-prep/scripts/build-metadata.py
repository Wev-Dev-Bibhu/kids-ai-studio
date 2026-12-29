#!/usr/bin/env python3
"""Build YouTube metadata from a storyboard + assets. Usage:
build-metadata.py storyboard.json metadata.json [--title T] [--thumbnail P]
                 [--synthetic-media true|false] [--run-id ID]

Emits the resolved run id as metadata['run_id'] so publish.py's approval gate
can find the approval record without the caller re-supplying it. Run id order:
--run-id, then $STUDIO_RUN_ID, then a run_id already in the input. If none
resolve, this exits non-zero rather than write run-id-less metadata the gate
cannot check (fail closed)."""
import json
import os
import sys

PILLAR_CATEGORY = {"educational": "27", "rhymes": "10", "songs": "10",
                   "stories": "24", "fun": "24"}
# Explicit GenAI-disclosure intent per content type. YouTube requires disclosure of
# realistic AI-generated/altered content at upload; a stylised cartoon is not.
CONTENT_TYPE_SYNTHETIC = {"animation": False, "realistic": True,
                          "voice-clone": True}

def resolve_run_id(sb, cli_run_id):
    """Resolve the run id publish.py's approval gate keys on.

    Order: --run-id > $STUDIO_RUN_ID > run_id already in the input. Never
    silently omit it: a public upload with no run id is refused closed
    downstream, so failing here surfaces the cause at the metadata step.
    """
    return (cli_run_id or os.environ.get("STUDIO_RUN_ID")
            or sb.get("run_id"))

def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    sb = json.load(open(sys.argv[1], encoding="utf-8"))
    out_path = sys.argv[2]
    title = None
    thumb = "metadata/thumbnail.jpg"
    synth = None
    run_id = None
    args = sys.argv[3:]
    for i, a in enumerate(args):
        if a == "--title" and i + 1 < len(args):
            title = args[i + 1]
        if a == "--thumbnail" and i + 1 < len(args):
            thumb = args[i + 1]
        if a == "--synthetic-media" and i + 1 < len(args):
            synth = args[i + 1].lower() in ("1", "true", "yes")
        if a == "--run-id" and i + 1 < len(args):
            run_id = args[i + 1]

    run_id = resolve_run_id(sb, run_id)
    if not run_id:
        print("FAIL: no run id resolved — pass --run-id, set $STUDIO_RUN_ID, or "
              "include 'run_id' in the input. publish.py's approval gate needs "
              "it to check the approval record; refusing to write run-id-less "
              "metadata (fail closed).")
        sys.exit(1)

    en_lines = [s["narration"]["en"] for s in sb["scenes"]]
    hi_lines = [s["narration"]["hi"] for s in sb["scenes"]]
    pillar = sb.get("pillar", "educational")
    content_type = sb.get("content_type", "animation")
    synthetic = synth if synth is not None else CONTENT_TYPE_SYNTHETIC.get(content_type)
    if synthetic is None:
        print(f"FAIL: unknown content_type '{content_type}'; pass --synthetic-media "
              "true|false to make the GenAI-disclosure decision explicitly")
        sys.exit(1)
    meta = {
        "run_id": run_id,
        "title": title or sb.get("title", "Untitled"),
        "description_en": " ".join(en_lines)[:4500],
        "description_hi": " ".join(hi_lines)[:4500],
        "tags": ["kids", "children", "bilingual", "hindi", "english", pillar],
        "categoryId": PILLAR_CATEGORY.get(pillar, "27"),
        "defaultLanguage": "en",
        "localizations": {
            "en": {"title": title or sb.get("title", "Untitled")},
            "hi": {"title": sb.get("title_hi", title or sb.get("title", "Untitled"))},
        },
        "thumbnail": thumb,
        "made_for_kids": True,
        "content_type": content_type,
        "contains_synthetic_media": synthetic,
    }
    json.dump(meta, open(out_path, "w", encoding="utf-8"), indent=2,
              ensure_ascii=False)
    print(f"OK: wrote {out_path} (run_id={run_id}, categoryId={meta['categoryId']}, "
          f"made_for_kids=True, content_type={content_type}, "
          f"contains_synthetic_media={synthetic})")

if __name__ == "__main__":
    main()
