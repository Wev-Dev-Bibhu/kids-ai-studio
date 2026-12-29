# Workflow state machine

## Transition table (forward-only)

| From | To | Guard |
|------|----|-------|
| (none) | idea | `open <run_id>` |
| idea | scripted | script-en.json exists + valid |
| scripted | storyboarded | storyboard.json exists + valid |
| storyboarded | assets_ready | asset manifest complete |
| assets_ready | rendered | renders/*.mp4 exist |
| rendered | qa_pending | qa run started |
| qa_pending | approved | **approval record exists** |
| approved | uploaded | private upload recorded |
| uploaded | scheduled/published | publish/schedule after approval |

## Statuses (plan §8)

`idea, scripted, storyboarded, assets_ready, rendered, qa_pending, approved,
uploaded, scheduled/published`, plus `awaiting-approval` (held at the gate) and
`failed` (with `error` + `retry_count`).

## Approval record shape

```json
{"run_id": "video-001-run-1", "approver": "human name",
 "timestamp": "2026-11-09T10:00:00Z", "decision": "approved"}
```

## Idempotency keying

- Stage output exists and validates → skip the stage.
- Retry key = (stage name + hash of inputs); a repeated key must be a no-op.
- Upload is keyed by run id; a recorded `videoId` short-circuits re-insert.
