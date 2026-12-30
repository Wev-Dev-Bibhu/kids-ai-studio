# Handoff: media-producer -> qa-reviewer

- **Task:** Independently verify the **video-005 v3-dialogue** re-render (run `bibhuti-20261229T144500Z`) — Hindi-only, realistic Blender 3D — with per-character dialogue voices, narration-based emotion timelines, 33 ms lip-sync, and the armature-rigged + image-PBR characters; adjudicate the updated review package.
- **Status:** ready
- **Render pass:** **v3-dialogue** — partial re-run of Phase 2 after content v3-dialogue (R8). Every scene is now first-person dialogue spoken by its on-screen lead with its locked Kokoro HI voice (tunnu `hm_psi` / diya `hf_beta`, NO single narrator, no `hf_alpha`), with a narration-based emotion timeline and 33 ms acoustic visemes per turn; all 15 shots re-rendered with `--visemes` + `--emotions`; SFX byte-identical (reused); rhyming-song bed unchanged (ducking re-verified); `hi.srt` rebuilt from the new narration.

## Objective
Independently review `projects/video-005/renders/video-005-hi.mp4` + its 15 rendered Blender 3D shots (rigged characters, dialogue voices, emotion timeline, 33 ms viseme lip-sync), the ducked rhyming-song bed, `hi.srt` sidecar, `asset-manifest.json` and `license-records.json`, and produce `projects/video-005/qa-report.json` (pass 3) + `projects/video-005/metadata/` per the QA process (verdict READY/BLOCKED).

## Output format
- `projects/video-005/qa-report.json` — pass 3; verdict, per-check PASS/WARN/FAIL with independent evidence, all manifest deviations D1–D16 adjudicated.
- `projects/video-005/metadata/` — metadata + thumbnail per publishing-prep (Hindi-only; `made_for_kids=true`; thumbnail should be regenerated from THIS v3 render — the current `metadata/thumbnail.jpg` is from v2-realism).
- `_fleet/local/handoffs/08-qa-reviewer-to-studio-coordinator.md` (next sequence) per `HANDOFF.template.md`.
- Ledger row R10 -> done with artifact paths; do NOT upload; approval gate stays closed.

## Sources and tools
- **Content contract (final, do not edit):** `projects/video-005/storyboard.json` (`version: v3-dialogue`, 15 scenes, 195 s, per-scene `character_id`/`voice_id`/`dialogue_turns[]`/`narration.hi`==joined turns), `projects/video-005/script-hi.json`.
- **Prior handoffs:** `_fleet/local/handoffs/06-content-author-to-media-producer.md` (v3 contract + emotion expectations), `_fleet/local/handoffs/03-media-producer-to-qa-reviewer.md` (proven pipeline + realism re-run details + failed approaches).
- **Deliverables (v3-dialogue):**
  - `projects/video-005/renders/video-005-hi.mp4` — final render, 193.417 s (4642 frames), 1280x720 24 fps h264 yuv420p + AAC 48 kHz stereo, measured **-14.1 LUFS, LRA 3.7, TP -1.7 dBFS** (`logs/render-measure.json`), no burned subtitles.
  - `projects/video-005/clips/scene-001..015.mp4` + `.qa.json` — 15 rigged Blender shots (312 frames / 13.000 s each), QA `decision=pass`; every `.qa.json` has 21-key `realism_checks`: 14 realism rules (+ `image_pbr_maps:true`, `armature_rig:true`, `bone_count:11`) + `narration_based_emotion` cue count + `lipsync_visemes` cue count + `burn_subtitles:false`.
  - `projects/video-005/scenes/scene-001..015.json` — v3 specs (`dialogue.voice_id` per lead, `dialogue_turns[]`, `visemes_path`, `emotions_path`, `narration_based_emotion:true`, `viseme_precision_ms:33`).
  - **Per-scene dialogue artefacts:** `projects/video-005/audio/dialogue/<scene_id>/` → `turn_00_<speaker>.wav`, `turn_00_<speaker>_visemes.json`, `turn_00_<speaker>_emotions.json`, `dialogue_hi.wav`, `dialogue_hi_manifest.json`.
  - **Scene audio:** `projects/video-005/audio/scene-001..015.wav` (13.000 s, 48 kHz mono, 0.2 s lead-in), `audio/scene-001..015_visemes.json` (turn cues shifted +0.2 s, `method: acoustic_tight_33ms`), `audio/scene-001..015_emotions.json` (turn cues shifted +0.2 s), `audio/dialogue-fit.json` (per-scene speaker/voice/speed/spoken seconds/viseme+emotion cue counts/emotion list).
  - `projects/video-005/audio/sfx.wav` (41 cues, 193.4 s, **byte-identical to v2** — md5 195d2124b7fa3908e0f3a845d678cc2d), `audio/sfx-schedule.json`.
  - `projects/video-005/assets/music/{rhyming-song-bed.wav,rhyming-song-bed-mixed.wav,bed-envelope.json}` — unchanged from v2.
  - `projects/video-005/subtitles/hi.srt` + `hi.srt.meta.json` — rebuilt from v3 `narration.hi`, 15 cues verbatim, sidecar only.
  - `projects/video-005/asset-manifest.json` — v3: `render_pass: v3-dialogue`, `dialogue_pipeline`, `voice_cast`, `voices` (dual voices), per-scene `dialogue`/`dialogue_turns`/`voice_id`/`dialogue_track` (turn wav/visemes/emotions, cue counts, emotion cues), `realism_checks`, `deviations` D1–D16, `counts`.
  - `projects/video-005/license-records.json` — 4 assets (voice record now names hm_psi + hf_beta dialogue synth); Kokoro licence WARN carried.
  - `projects/video-005/scripts/` — new `gen_dialogue_audio.py`, `measure_render.py`; updated `make_scene_specs.py`, `render_shots.py`, `gen_manifest.py`; unchanged `gen_sfx.py`, `gen_music.py`, `gen_subtitles.py`, `assemble.py`.
  - `projects/video-005/logs/` — `render-batch-v3-dialogue.log`, `render-summary.json` (15/15 OK, attempt=1, failed=[], 1789 s), `render-measure.json`, `build-{tunnu,diya}-v3.log`, `assemble-ffmpeg.log`, per-scene `render-scene-0NN.log`.
  - `assets/characters/blender/{tunnu,diya}.blend` — rebuilt **rigged** with `character_builder.py` (CHAR_ARMATURE 11 bones + image PBR maps; 261,621 B / 266,326 B).
- **Checkers to re-run independently:**
  - `python3 .opencode/skills/music-and-licensing/scripts/check-licenses.py projects/video-005/license-records.json` -> OK 4 assets.
  - `python3 .opencode/skills/music-and-licensing/scripts/check-rhyming-song.py projects/video-005/asset-manifest.json` -> PASS (2 beds).
  - `python3 projects/video-005/validate_storyboard_hi.py` -> exit 0.
- **Read `asset-manifest.json -> deviations` (D13–D16 new) and `license-records.json -> warnings` first.**

## Boundaries
- **Review only** — do not re-render, do not edit deliverables, do not upload, do not open the approval gate.
- Hindi-only run: `narration.en` is intentionally absent (override in production-order); do not fail for missing English.
- Do not substitute bundled `validate-storyboard.py` (fails on HI-only by design); use `projects/video-005/validate_storyboard_hi.py`.
- Do not edit `storyboard.json` / `script-hi.json` (validated contract) or the per-scene dialogue text.
- Do not delete any `_fleet/` handoff files or prior ledger rows; append only.
- Stop at the QA report + metadata + handoff; if you find a blocking defect, write it in `qa-report.json` + your handoff and return to the orchestrator — do not fix media yourself.

## Context digest
- **Run/scope:** video-005, run `bibhuti-20261229T144500Z`, Hindi-only, realistic Blender 5.3.1 EEVEE 3D, stop-at-approval. Story unchanged ("टुन्नू और पहाड़ी की गूँज — मीठे बोलो, मीठा सुनो!"), 15 scenes × 13 s, lead rotation `T T T T T D D T T D T T D T D`, 4 xfades (after scene-008/011/012/014, 0.4 s) → 193.4 s programme.
- **Voices (v3-dialogue):** every scene voiced by its on-screen lead via `integrations/tts/dialogue_synth.py` (Kokoro-82M, lang='hi'): tunnu -> **hm_psi** (scenes 001–005, 008, 009, 011, 012, 014), diya -> **hf_beta** (scenes 006, 007, 010, 013, 015). `voice_cast.distinct_voices_used = ['hf_beta','hm_psi']`. Independent pitch evidence (median f0): tunnu ≈129–138 Hz (male range), diya ≈180–188 Hz (female range) — audibly distinct speakers. No `hf_alpha` anywhere. One turn per scene, one speaker per shot.
- **Audio fitting (D15):** dialogue_synth at registry speed 0.96; 5 scenes exceeded the 12.35 s budget so the per-turn speed was nudged: scene-001 0.991, scene-002 1.101, scene-003 1.080, scene-009 1.037, scene-011 0.996; other 10 at 0.96. All final scene wavs 13.000 s, 0.2 s lead-in, per-turn warm EQ/compressor/loudnorm -16 from dialogue_synth. Per-scene RMS -17.6..-15.8 dBFS (all audible).
- **Emotion timeline (D14):** narration-based per turn (`emotion_timeline.extract_emotions`), cues shifted +0.2 s for the scene wav. Cue counts per scene: 001=4, 002=6, 003=6, 004=11, 005=4, 006=7, 007=5, 008=7, 009=5, 010=6, 011=7, 012=5, 013=8, 014=5, 015=5 (total 91). Sanity: questions -> curious (scenes 003/004/010/015); scene-008 ends `sad` as the face falls ("मेरा चेहरा उतर गया"); scene-009 opens sad ("उदास", "कड़वी"); scene-011 happy -> excited; choruses (012/014) excited/happy/curious/happy/excited. `realism_checks.narration_based_emotion` in each `.qa.json` equals the emotion cue count; `lipsync_visemes` equals the viseme cue count (101–122 per scene, `acoustic_tight_33ms`, 33 ms frames).
- **Tool fixes made (documented D14 + D16):**
  - `integrations/blender/emotion_timeline.py` — anchored keyword matching at a word start (raw substring gave false `sad` on "देखो"⊃"खो", "चारों"⊃"रो" in scenes 001/004/010/013), quote-tolerant clause split, +2 explicit Hindi sad cues ("कड़वी", "उतर गया").
  - `integrations/blender/character_builder.py` — `attach_armature_rig` now sets pivots' `matrix_basis = world matrix` (parent_inverse cancels bone-tail) so pivots stay world-aligned under their bone.
  - `integrations/blender/scene_renderer.py` — whole-character locomotion now drives `CHAR_ARMATURE` when present (bone-parented head/arms/legs/tail follow the armature) instead of `CHAR_ROOT`; kinematics equivalent to v2. Kept the armature/PBR QA fields (`image_pbr_maps`, `armature_rig`, `bone_count`) the framework added mid-run.
- **Realism framework:** `config/render_realism.json` v1.0 (14 rules) unchanged and applied; every `.qa.json` has all 14 rules true except `planar_reflection` false on the 10 sunny_hill/magic_forest scenes (N/A, D11); `hdri_sky='procedural_hdri_multiple_scattering'` (D12); plus `image_pbr_maps:true`, `armature_rig:true`, `bone_count:11` on all 15; `burn_subtitles:false` on all 15. Manifest `realism_all_applicable_true=true` for all 15.
- **Render facts (measured, `logs/render-measure.json`):** 193.417 s / 4642 frames, 1280x720 24 fps h264 yuv420p + AAC 48 kHz stereo, -14.1 LUFS / LRA 3.7 / TP -1.7 dBFS. 15/15 clips OK attempt=1, failed=[], 1789 s, 3 workers. Spot motion check (frame-diff at 4 sample times): scene-003 7.2–8.0, scene-008 3.2–5.3, scene-014 1.0–1.5 — non-static.
- **Bed & SFX:** SFX byte-identical to v2; rhyming-song bed + pre-ducked mix unchanged; measured in final mix: ducked -38.3 dBFS, gentle -34.2, chorus -30.3; bed present in final mix (corr 0.062–0.194 across scene centre windows, ls-gain 1.12–1.50). Licenses valid.
- **Deviations to adjudicate (D1–D16 total; new this pass D13–D16):** D13 v3 dialogue re-render; D14 emotion_timeline fixes; D15 dialogue speed nudges on 5 scenes; D16 armature rig + image PBR adopted mid-run + two rig-integration fixes (first wave on pre-armature blends discarded and fully re-rendered). D1–D12 carried from v2 (D3 superseded, D10 historical).
- **Prior open items unchanged:** D1 echo light-ripple FX omitted; D2 scene-005 bunny ear omitted; D4 Kokoro licence WARN; D11 planar N/A; D12 sky type; D5/D10 stylised-realistic look. QA pass 2 verdict was READY, 34 PASS / 6 WARN / 0 FAIL.
- **Note for QA:** the v2 QA `metadata/thumbnail.jpg` predates this render (look is similar but textures/rig changed slightly) — regenerate from the v3 render if you refresh metadata.

## Failed approaches
- **Do NOT render with the updated `character_builder.attach_armature_rig` as shipped** — `po.matrix_world = mw` after bone-parenting leaves local axes rotated by the bone tail and detaches head/arms from `CHAR_ROOT` locomotion (verified: tunnu dry-frame showed floating head/arms). Fixed via `matrix_basis = mw` + renderer drives `CHAR_ARMATURE`.
- **Do NOT skip the armature detection when moving the character** — with bone-parented pivots, moving `CHAR_ROOT` moves only the torso; `scene_renderer.apply_animation` must move `CHAR_ARMATURE` (patched).
- **Do NOT pass a turn's raw visemes/emotions JSON to the renderer** — they are turn-local (start at 0) while the scene wav has a 0.2 s lead-in; use the shifted `audio/scene-XXX_visemes.json` / `_emotions.json` (shift = 0.2 s, built by `gen_dialogue_audio.py`).
- **Do NOT run `gen_audio.py`/`make_scene_specs.py` from v2** — they hardcode `hf_alpha` single narrator. v3 uses `gen_dialogue_audio.py` + updated `make_scene_specs.py`.
- **Do NOT rely on `dialogue_synth` alone to fit 13 s** — it applies no speed loop; `gen_dialogue_audio.py` nudges speed per turn when > 12.35 s.
- **Render must be launched detached** (`nohup … & disown`); foreground waits for full batches were unreliable. One wave, 3 workers, never clean Blender temp frame dirs mid-render.
- **emotion_timeline raw substring match** — "खो"⊂"देखो", "रो"⊂"चारों" gave false `sad` cues; fixed with word-start anchoring.
- System `python3` lacks numpy/PIL → use `integrations/tts/.venv/bin/python` for numpy/soundfile work (PIL is not installed there either).

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-005/renders/video-005-hi.mp4` | final Hindi render, 193.417 s, 1280x720 24 fps, h264+AAC 48 kHz, -14.1 LUFS, TP -1.7 (v3-dialogue) | final |
| `projects/video-005/clips/scene-001..015.{mp4,qa.json}` | 15 rigged Blender shots (312 fr/13.0 s), QA pass, realism_checks incl. armature_rig/bone_count/image_pbr_maps + narration_based_emotion + lipsync_visemes | final |
| `projects/video-005/audio/dialogue/<sid>/` | per-turn wav + visemes + emotions + combined wav + dialogue_hi_manifest.json (15 scenes) | final |
| `projects/video-005/audio/scene-001..015.wav` + `_visemes.json` + `_emotions.json` | scene narration (13.000 s, 0.2 s lead-in), scene-aligned 33 ms visemes, scene-aligned emotion timeline | final |
| `projects/video-005/audio/dialogue-fit.json` | per-scene speaker/voice/speed/spoken s/cue counts/emotions | final |
| `projects/video-005/audio/sfx.wav`, `sfx-schedule.json` | 41 cartoon SFX cues (byte-identical to v2) | final |
| `projects/video-005/assets/music/*` | required rhyming-song bed + pre-ducked mix + envelope (unchanged) | final |
| `projects/video-005/subtitles/hi.srt` (+ `.srt.meta.json`) | 15 cues, v3 narration verbatim, sidecar only | final |
| `projects/video-005/scenes/scene-001..015.json` | v3 scene specs (dialogue_turns, voice_id, visemes/emotions paths) | final |
| `projects/video-005/asset-manifest.json` | v3 manifest: dialogue pipeline, voice cast, per-scene dialogue track + realism checks, D1–D16 | final |
| `projects/video-005/license-records.json` | 4 assets, dual-voice dialogue source, Kokoro WARN | final |
| `projects/video-005/scripts/gen_dialogue_audio.py`, `measure_render.py` | new scripts; updated `make_scene_specs.py`, `render_shots.py`, `gen_manifest.py` | final |
| `projects/video-005/logs/{render-batch-v3-dialogue.log,render-summary.json,render-measure.json,build-*-v3.log}` | render/measure evidence | final |
| `assets/characters/blender/{tunnu,diya}.blend` | rigged + PBR-image characters (11-bone CHAR_ARMATURE) | final (v3) |
| `integrations/blender/{character_builder.py,scene_renderer.py,emotion_timeline.py}` | armature transform fix, armature-aware locomotion, emotion-keyword/quote fix | final |
| v2 backup | `/private/var/folders/…/T/opencode/video-005-v2backup/` (temp) | temp |

## Acceptance criteria
- [ ] `qa-report.json` pass 3 verdict + per-check evidence; D1–D16 adjudicated (esp. D13–D16).
- [ ] Independent verify: 193.4 s ±0.1 s, 1280x720 24 fps h264 yuv420p + AAC 48 kHz, loudness ≈ -14 LUFS (≥ -16), TP ≤ -1.
- [ ] Independent verify: all 15 clips are Blender-rendered (312 frames, QA pass, non-zero motion), every `.qa.json` has all 14 realism rules applicable-true + `image_pbr_maps:true`, `armature_rig:true`, `bone_count:11`, `burn_subtitles:false`.
- [ ] Independent verify: two distinct locked voices used (tunnu hm_psi / diya hf_beta), one speaker per scene = lead, no `hf_alpha`, ALL 15 scene wavs non-silent; per-turn visemes (33 ms) + emotion cues present and shifted correctly; `narration_based_emotion` + `lipsync_visemes` counts in `.qa.json` match the JSON cue counts.
- [ ] Independent verify: `hi.srt` 15 cues == `narration.hi` verbatim; no burned captions.
- [ ] Independent verify: rhyming-song bed present in final mix, ducked under narration base, chorus lift at scene-012/014, gentle at 011/013; license record valid.
- [ ] `check-licenses.py`, `check-rhyming-song.py`, `validate_storyboard_hi.py` pass; Kokoro licence WARN noted.
- [ ] `metadata/` updated (Hindi-only, made_for_kids=true, synthetic-media policy; thumbnail from v3 render); ledger R10 done; `08-qa-reviewer-to-studio-coordinator.md` written; nothing uploaded; gate closed.

## Open questions
- Accept the armature-rigged + image-PBR look (v3) as the final realistic-3D look, with the two rig-integration fixes (D16)?
- Accept the emotion_timeline keyword/quote fixes (D14) as tooling corrections rather than a content change?
- Accept the 5 dialogue speed nudges (D15; max 1.101, scene-002) vs the 0.96 registry speed?
- Hindi gender nuance (पहाड़ी बोले / पहाड़ी ने कहा) unchanged in content — flag if still a WARN.
- Should the v2-vs-v3 look change (armature/PBR textures) trigger a fresh human-gate visual check at R11?
