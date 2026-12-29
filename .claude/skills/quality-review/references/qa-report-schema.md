# qa-report.json shape

```json
{
  "run_id": "video-001-run-1",
  "checks": [
    {"name": "loudness", "verdict": "PASS", "evidence_path": "renders/render.log"},
    {"name": "subtitle-timing", "verdict": "FAIL",
     "evidence_path": "subtitles/en.srt",
     "repro_command": "ffprobe -i renders/en.mp4"},
    {"name": "asr-vs-script", "verdict": "WARN", "note": "one name mismatch"}
  ],
  "hindi_verification": {
    "verdict": "FAIL",
    "findings": [{"scene_id": "scene-007", "issue": "verb gender", "quote": "..."}]
  },
  "recommendation": "BLOCKED",
  "summary": "subtitle drift in EN; Hindi gender error in scene-007"
}
```

`recommendation` is READY only when no check is FAIL and all automated checks ran.
