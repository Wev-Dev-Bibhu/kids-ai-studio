# FFmpeg render template

## Stage 1 — per-scene clip

ffmpeg -loop 1 -i images/<sid>.png -i audio/<lang>/<sid>.wav -t <dur> \
  -c:v libx264 -pix_fmt yuv420p -r 25 -c:a aac -ar 48000 \
  -shortest scenes/<lang>/<sid>.mp4

## Stage 2 — join (concatenate in scene_id order)

Prefer the concat demuxer for hard cuts; use `xfade` when the storyboard says so:
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0][1]xfade=transition=fade:duration=0.5" out.mp4

## Stage 3 — music ducking + narration

ffmpeg -i video.mp4 -i narration.wav -i music.mp3 -filter_complex \
  "[1:a]volume=1.0[voice];[2:a]volume=0.18[music];[voice][music]amix=inputs=2:duration=first[a]" \
  -map 0:v -map "[a]" -c:v copy mix.mp4

## Stage 4 — burn subtitles

ffmpeg -i mix.mp4 -vf "subtitles=subtitles/<lang>.srt:force_style='Fontsize=28'" burned.mp4

## Stage 5 — loudness normalise + encode

Pass 1 (measure): ffmpeg -i burned.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
Pass 2 (apply with measured values) then encode:
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k

## Notes

- Sort scenes by scene_id, never by filesystem order — reproducibility depends on it.
- Keep -r 25 and yuv420p for broad player compatibility.
- Write every command to renders/render.log so a failure is diagnosable.
