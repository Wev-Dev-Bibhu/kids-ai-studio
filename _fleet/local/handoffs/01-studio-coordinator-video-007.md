# Handoff: studio-coordinator -> content-author (video-007)

- **Run ID:** `studio-20261229T232200Z`
- **Project:** `video-007` — *"The Secret of the Glowing Berry"* / *"चमकती जामुन का राज़"*
- **Approval gate:** `closed` (private-first only; never auto-publish)
- **Production order:** `projects/video-007/production-order.json`

## Objective
Produce an original, high-retention preschool mystery + teamwork story (ages 2–6) backed by 2026 YouTube Kids trend research, using three brand-new rigged 3D characters speaking in distinct voices.

## Output format
- `projects/video-007/topic.json`
- `projects/video-007/storyboard.json`
- `projects/video-007/renders/video-007-en.mp4` + `video-007-hi.mp4`
- `projects/video-007/subtitles/video-007-{en,hi}.srt` (sidecar only — no burned-in subtitles)
- `projects/video-007/qa-report.json` + `license-records.json`

## Sources and tools
- Web trend research (2026): "Follow the Glow" mystery + combined-superpower teamwork + counting/colors
- `config/character_registry.json` (`milo` bunny, `luna` bear, `pip` tiger)
- `config/render_realism.json` (14-point Blender 5.3 realism rules + 11-bone Armature + image PBR maps)
- `integrations/tts/dialogue_synth.py` (Kokoro-82M multi-voice, EN: `am_puck`/`af_heart`/`af_sky`, HI: `hm_omega`/`hf_alpha`/`hf_beta`)
- `integrations/blender/emotion_timeline.py` (Narration-Based Emotion) + `lipsync_adapter.py` (33ms lip-sync)
- `integrations/tts/cartoon_sfx.py` (original royalty-free SFX track)

## Boundaries
- Zero spoken onomatopoeia/SFX words in dialogue lines.
- Zero burned-in subtitles on MP4 renders.
- Approval gate remains closed pending human sign-off.
