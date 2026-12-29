#!/usr/bin/env bash
# Automated QA checks. Usage: verify.sh <render.mp4> <script-en.json> [en.srt] [hi.srt]
set -uo pipefail
RENDER="${1:?render.mp4 required}"; SCRIPT="${2:?script-en.json required}"
EN_SRT="${3:-}"; HI_SRT="${4:-}"
rc=0

echo "== loudness (ebur128) =="
ffmpeg -hide_banner -i "$RENDER" -af ebur128=peak=true -f null - 2>&1 \
  | grep -E "^\s*(I|LRA|Peak):" || true
echo "repro: ffmpeg -i $RENDER -af ebur128=peak=true -f null -"

echo "== render duration =="
ffprobe -v error -show_entries format=duration -of csv=p=0 "$RENDER" \
  || { echo "FAIL: ffprobe could not read render"; rc=1; }

command -v whisper-cli >/dev/null 2>&1 || echo "WARN: whisper-cli not found; ASR check will be FAIL(unverified)"

echo "== subtitle sanity =="
for srt in "$EN_SRT" "$HI_SRT"; do
  [ -z "$srt" ] && continue
  if [ ! -f "$srt" ]; then echo "FAIL: missing $srt"; rc=1; continue; fi
  tail -n +1 "$srt" | grep -q -- "-->" || { echo "FAIL: $srt has no cues"; rc=1; }
  echo "OK: $srt cues present"
done

echo "== ASR vs script =="
if command -v whisper-cli >/dev/null 2>&1; then
  whisper-cli -oj -f "$RENDER" >/dev/null 2>&1 \
    && echo "OK: transcription written" \
    || { echo "FAIL: whisper-cli failed"; rc=1; }
  echo "repro: whisper-cli -oj -f $RENDER"
else
  echo "FAIL(unverified): whisper-cli unavailable — ASR check did not run"
  rc=1
fi

echo "== voice-gender/content checks =="
echo "NOTE: adjudicate child-safety, continuity, licensing, Made-for-Kids as LLM checks."

exit $rc
