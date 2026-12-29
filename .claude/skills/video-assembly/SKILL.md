---
name: video-assembly
description: |
  Deterministic FFmpeg pipeline for assembling scenes, EN/HI narration, licensed music, subtitles, and transitions into an MP4 using reusable templates. Use when all assets for a storyboard are present, when re-rendering after a fix, or when audio mixing and subtitle burn-in need to be reproduced exactly.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/render.sh *)
x-fleetsmith-origin: human
---

Deterministic (code) skill for the **media-producer** agent (work type #9, the
render fan-in). It assembles images, narration, music, subtitles, and transitions
into `renders/*.mp4` with FFmpeg and reusable templates — the one true fan-in
barrier in the pipeline, run only after all assets exist. Scope note: serves
media-producer; it wraps a bundled script so a re-render is byte-reproducible.

**With this skill vs without:** a without-skill run hand-writes FFmpeg commands and
gets a different mix and subtitle alignment every time — un-reproducible, with
drifting loudness; a with-skill run calls one script that produces two (EN and HI)
deterministic MP4s at a fixed loudness target, with burned subtitles and correct
durations, so a re-render after any fix reproduces the same output.

## 1. This is the fan-in — wait for completeness

It runs only when, for every scene, the image, `audio_en`, and `audio_hi` exist and
music is selected (media-producer principle). Check the asset manifest first; a render
started with a missing asset buries the real defect inside an FFmpeg error.

## 2. The pipeline (per language)

1. Per scene: still image → clip of `duration_seconds` (`-loop 1 -t`), with the
   matching narration audio.
2. Join scenes with transitions (storyboard `transition`; `xfade` or hard cut).
3. Mux the narration track; mix music under it (side-chain duck).
4. Burn subtitles from `subtitles/<lang>.srt`.
5. Loudness-normalise the programme to the YouTube target (−14 LUFS integrated,
   true peak ≤ −1 dBTP) and encode H.264 `yuv420p` + AAC.
Repeat for EN and HI (same visuals, different audio + subtitles).

## 3. Reproducibility

Fix encoder settings and ordering in the template; never let the shell glob decide
scene order — sort by `scene_id`. Write `renders/<lang>.mp4` plus a render log.
Re-running after a fix must yield the same duration and loudness.

## 4. Call the parser, don't rebuild it

The storyboard→FFmpeg translation and the loudness/subtitle steps are exactly the kind
of work that must live in code, not prose:

`bash scripts/render.sh storyboard.json <lang> renders/<lang>.mp4`

Read `references/ffmpeg-template.md` when adapting the filter graph, changing the
template/resolution, or debugging a render. The script writes `renders/render.log`
and exits non-zero with the failing stage named.
