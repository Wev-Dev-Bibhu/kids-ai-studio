---
name: publishing-prep
description: |
  Deterministic publishing methodology — build the metadata (title, description, tags, thumbnail), apply the Made-for-Kids policy setting and the GenAI-disclosure (`containsSyntheticMedia`) decision, upload as private via the YouTube Data API, and only make public or schedule after approval. Use after an approved QA package, when re-uploading after a fix, or when verifying that a video's policy settings match its content.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/build-metadata.py *), Bash(${CLAUDE_SKILL_DIR}/scripts/publish.py *)
x-fleetsmith-origin: human
---

Deterministic (code) skill for the **studio-coordinator** (work type #11). It
prepares metadata and uploads an approved video as private first via the YouTube
Data API, applying Made-for-Kids and policy settings, and publishes/schedules only
once the approval record exists. Scope note: serves studio-coordinator; it wraps a
bundled script so uploads are idempotent (no duplicate publishes).

**With this skill vs without:** a without-skill run uploads whatever it has, often
public, often without the Made-for-Kids setting and without any GenAI-disclosure
decision; a with-skill run refuses to upload without an approval record, uploads
**private** first, sets Made-for-Kids, localisations, and `containsSyntheticMedia`
explicitly, and records the resulting `videoId` so a re-run never double-publishes.

## 1. Refuse without approval

The plan §9 hard boundary is **enforced inside `publish.py`**, not by the caller.
Before building any upload body it loads the workflow store — the same JSON map
`studio-workflow/scripts/state.py` writes (`$STUDIO_JOB_STORE`, default
`database/jobs.json`), keyed by run id — and exits non-zero unless a **valid approval
record** exists (`status == "approved"` **and** `approval {approver, timestamp,
decision:"approved"}`). The run id comes from `--run-id`, else `$STUDIO_RUN_ID`, else
`metadata['run_id']`; a public/scheduled call with no resolvable approved run is
refused before the request is constructed. A **private-first** upload is deliberately
allowed without approval (it is reversible). Pass the run id explicitly so the gate
can find the record:

`python3 scripts/publish.py metadata.json renders/en.mp4 --run-id <run_id> --privacy private`

Before uploading, confirm the **approval checklist** is complete:

- [ ] a human approval record exists for this run id (approver + timestamp + decision);
- [ ] the Made-for-Kids audience setting (`selfDeclaredMadeForKids=true`) is correct;
- [ ] the **GenAI-disclosure decision** is made and recorded: is this realistic
  AI-generated or altered content (synthetic humans, voices, scenes, or events that a
  viewer could take as real)? YouTube **requires** disclosure at upload — if yes,
  `status.containsSyntheticMedia` must be `true`; a stylised cartoon is `false`. Never
  leave the value to a default; record the content type, the decision, and the value.

## 2. Build metadata

`python3 scripts/build-metadata.py storyboard.json metadata.json --run-id <run_id>`
assembles `title`,
`description`, `tags[]`, `categoryId` (27 Education / 24 Entertainment / 10 Music —
match the pillar), `defaultLanguage`, EN+HI `localizations`, the thumbnail path,
`content_type` + `contains_synthetic_media` (the GenAI-disclosure intent, set explicitly
per content type — see §1), and the **`run_id`** that ties the upload to its approval
record. The run id resolves `--run-id` → `$STUDIO_RUN_ID` → an existing `run_id` in
the input; if none resolve the script **fails closed** rather than write metadata the
approval gate cannot check. Title/thumbnail/description must be accurate and not
misleading (plan §9). Preview the metadata for the human.

## 3. Upload private first

`python3 scripts/publish.py metadata.json renders/en.mp4 --privacy private` calls
`videos.insert` with `part=snippet,status`, `status.privacyStatus=private`,
`status.selfDeclaredMadeForKids=true` (the Made-for-Kids audience setting is set via
`selfDeclaredMadeForKids`; `madeForKids` is the read-only result), and
`status.containsSyntheticMedia` set **explicitly** from `contains_synthetic_media`
(YouTube mandates GenAI disclosure of realistic synthetic/altered content at upload;
never leave it to a default). Then `thumbnails.set`. Record the returned `videoId`
**and the `containsSyntheticMedia` value** in the publishing record.

## 4. Publish / schedule only after approval

`publish.py ... --run-id <run_id> --privacy public` or `--publish-at <RFC3339>` — the
script refuses both until the workflow store holds a valid approval record for the run
(§1), so this transition cannot be skipped. Scheduling uses `status.publishAt`
(requires the channel's default privacy to be non-public). Uploads are idempotent: if
the run already has a `videoId`, publish.py updates/schedules rather than re-inserting.

## 5. Output

A publishing record (`videoId`, `privacy`, `publish_at?`, `metadata_path`,
`contains_synthetic_media`). Read
`references/youtube-api.md` for the exact fields, OAuth scopes, quota note, and the
idempotency rule. Requires YouTube Data API OAuth credentials in the environment —
never commit them.
