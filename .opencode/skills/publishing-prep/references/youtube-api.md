# YouTube Data API v3 — upload essentials

## Call

`POST https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status`

Scopes: `https://www.googleapis.com/auth/youtube.upload` (upload only) or
`.../youtube`. Quota: `videos.insert` costs 1 unit in the Video Uploads bucket
(100 calls/day). Max file 256 GB.

## Settable fields (request body)

| Field | Value for this studio |
|-------|-----------------------|
| snippet.title | accurate, not misleading |
| snippet.description | includes any required attribution |
| snippet.tags[] | relevant; never misleading |
| snippet.categoryId | 27 Education · 24 Entertainment · 10 Music |
| snippet.defaultLanguage | en (or hi) |
| localizations.{en,hi} | bilingual title/description |
| status.privacyStatus | **private first** |
| status.selfDeclaredMadeForKids | **true** (audience = made for kids) |
| status.publishAt | only after approval; needs non-public default |
| status.containsSyntheticMedia | **set explicitly** `true`/`false` per content type (GenAI disclosure) |

`status.containsSyntheticMedia` is a real, settable `videos.insert` field. YouTube
**requires** disclosure of realistic AI-generated or altered content (synthetic
humans, voices, scenes, or events a viewer could take as real) at upload time. Set it
explicitly from `content_type` — never leave it unset. Record the value in the
publishing record. Refs: developers.google.com/youtube/v3/docs/videos/insert ·
support.google.com/youtube/answer/14328491

`status.madeForKids` is **read-only** — you set the intent via
`selfDeclaredMadeForKids`. Thumbnail: separate `thumbnails.set` call with the
videoId.

## Approval gate (enforced in publish.py)

`status.privacyStatus=public` and `status.publishAt` are refused by `publish.py`
before any request body is built unless the workflow store
(`studio-workflow/scripts/state.py`, `$STUDIO_JOB_STORE`, default
`database/jobs.json`) holds a valid approval record for the run id
(`status approved` + `approval {approver, timestamp, decision:"approved"}`). Passing
`--privacy private` is allowed with no approval; the run id is resolved
`--run-id` → `$STUDIO_RUN_ID` → `metadata['run_id']`, so the normal pipeline
(build metadata, then publish) works without re-passing it — `build-metadata.py`
writes `run_id` into the metadata and fails closed if none can be resolved.

## Idempotency

Keep a publishing record keyed by run id: `{run_id: {videoId, privacy, publish_at}}`.
If a `videoId` exists, never re-insert — update/schedule instead. A re-run after a
fix must not create a second upload.

## Errors to expect

`invalidCategoryId`, `invalidTitle`, `invalidDescription`, `invalidPublishAt`,
`uploadLimitExceeded`. Surface the API error verbatim; do not retry a 400 blindly.
