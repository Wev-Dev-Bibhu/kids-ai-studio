#!/usr/bin/env bash
# Deterministic two-language render. Usage: render.sh <storyboard.json> <lang> <out.mp4>
set -euo pipefail
SB="${1:?storyboard.json required}"
LANG_CODE="${2:?lang (en|hi) required}"
OUT="${3:?output mp4 required}"
WF="$(mktemp -d)"
trap 'rm -rf "$WF"' EXIT

command -v ffmpeg >/dev/null || { echo "FAIL: ffmpeg not on PATH"; exit 1; }

# Sort scenes by scene_id (not filesystem order) for reproducibility.
mapfile -t IDS < <(python3 -c '
import json,sys
sb=json.load(open(sys.argv[1]))
for s in sorted(sb["scenes"], key=lambda x: x["scene_id"]):
    print("%s\t%s" % (s["scene_id"], s["duration_seconds"]))
' "$SB")
[ "${#IDS[@]}" -gt 0 ] || { echo "FAIL: no scenes"; exit 1; }

CONCAT="$WF/concat.txt"; : > "$CONCAT"
for row in "${IDS[@]}"; do
  sid="${row%%$'\t'*}"; dur="${row##*$'\t'}"
  [ -f "images/$sid.png" ]      || { echo "FAIL: missing image images/$sid.png"; exit 1; }
  [ -f "audio/$LANG_CODE/$sid.wav" ] || { echo "FAIL: missing audio/$LANG_CODE/$sid.wav"; exit 1; }
  ffmpeg -y -loop 1 -i "images/$sid.png" -i "audio/$LANG_CODE/$sid.wav" -t "$dur" \
    -c:v libx264 -pix_fmt yuv420p -r 25 -c:a aac -ar 48000 -shortest \
    "$WF/$sid.mp4" >>renders/render.log 2>&1 || { echo "FAIL: scene $sid"; exit 1; }
  echo "file '$WF/$sid.mp4'" >> "$CONCAT"
done

ffmpeg -y -f concat -safe 0 -i "$CONCAT" -c copy "$WF/joined.mp4" >>renders/render.log 2>&1
# Burn subtitles if present, then loudness-normalise to -14 LUFS / TP -1.
SUB="subtitles/$LANG_CODE.srt"
VF=(); [ -f "$SUB" ] && VF=(-vf "subtitles=$SUB")
ffmpeg -y -i "$WF/joined.mp4" "${VF[@]}" \
  -af loudnorm=I=-14:TP=-1.0:LRA=11 \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart \
  -c:a aac -b:a 192k "$OUT" >>renders/render.log 2>&1 || { echo "FAIL: encode"; exit 1; }

echo "OK: $OUT"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
