# Handoff: content-author -> media-producer

- **Task:** Re-run Phase 2 for **video-005** (run `bibhuti-20261229T144500Z`) — **v3-dialogue**: synthesize true multi-character dialogue (per-character locked Kokoro HI voices), narration-based emotion timelines and 33 ms visemes, then re-render the 15 Blender shots and re-assemble the Hindi render from `projects/video-005/storyboard.json` (`version: v3-dialogue`).
- **Status:** ready

## Objective
Regenerate the video-005 Hindi media from the updated v3-dialogue storyboard/script: for every scene call `integrations/tts/dialogue_synth.py` on the scene's `dialogue_turns[]` (one speaker = the on-screen lead, locked voice `tunnu -> hm_psi` / `diya -> hf_beta`) so each scene gets a dialogue WAV, per-turn emotion timeline JSON and per-turn 33 ms viseme JSON, then render each shot with the scene's `--visemes` + `--emotions` timeline (keeping the 14-point realism framework) and re-assemble the final Hindi video with the unchanged SFX / ducked rhyming-song bed / `hi.srt` sidecar.

## Output format
All under `projects/video-005/` (paths per `production-order.json -> asset_contract`), same layout as the v2-realism run but dialogue-driven:
- `scenes/<scene_id>.json` — 15 Blender scene specs; copy `character_id`, `environment_id`, `action`, `animation`, `duration_seconds` verbatim from the storyboard; add the scene's `dialogue_turns[]` (speaker == `character_id`), `dialogue.voice_id` = scene `voice_id` (`hm_psi`/`hf_beta`), `dialogue.language: "hi"`, `spoken_onomatopoeia: false`; `render.burn_subtitles: false`; 1280x720, 24 fps, samples 16; keep the realism settings (`config/render_realism.json`).
- `audio/<scene_id>/` (or the existing `audio/` layout) — per scene: `dialogue_synth.synth_dialogue_scene(turns, "hi", out_dir)` outputs `turn_NN_<speaker>.wav`, `dialogue_hi.wav` (combined scene dialogue), `turn_NN_<speaker>_visemes.json` (33 ms cues), `turn_NN_<speaker>_emotions.json`, `dialogue_hi_manifest.json`. Fit the combined dialogue into the 13.0 s scene budget (same loudnorm I=-16 TP=-2 per-scene post as before; all 15 scenes are 13 s).
- `clips/<scene_id>.mp4` + `clips/<scene_id>.qa.json` — re-render all 15 shots with the scene lead, its visemes + emotion timeline, realism checks intact.
- `audio/sfx.wav` — unchanged SFX cue schedule from the storyboard `sfx[]` (41 cues) — can be reused from v2 if offsets/keys are unchanged (they are).
- `assets/music/` — rhyming-song bed + pre-ducked mix unchanged from v2 (chorus/ducking structure unchanged; `background_song_note` unchanged). Re-verify ducking against the new dialogue audio.
- `subtitles/hi.srt` — 15 cues built from each scene's `narration.hi` (== joined `dialogue_turns` text), sidecar only, no burned captions.
- `renders/video-005-hi.mp4` — 15 clips, 4 xfade joins (after scene-008, 011, 012, 014 at 0.4 s) → ~193.4 s, H.264 yuv420p + AAC 48 kHz, loudnorm ~-14 LUFS / TP -1.
- `asset-manifest.json` (v3: per scene dialogue_turns, voice_id, per-turn wav/visemes/emotions paths, clip, QA, render config) and `license-records.json` — keep prior entries, note any new items.
- Handoff `_fleet/local/handoffs/07-media-producer-to-qa-reviewer.md` per `HANDOFF.template.md`.

## Sources and tools
- **Contract (read first):** `projects/video-005/storyboard.json` (`version: v3-dialogue`) — per scene: `character_id` (lead/speaker), `voice_id` (`hm_psi` for tunnu, `hf_beta` for diya), `dialogue_turns[]`, `narration.hi` (== joined turns text), plus unchanged `duration_seconds`, `environment_id`, `action`, `animation`, `sfx`, `transition`, `motion_prompt`. Top-level `narration_voice` explains the dialogue mode.
- **Master script:** `projects/video-005/script-hi.json` (`version: v3-dialogue`) — 15 segments mirror the storyboard 1:1 (same text, speaker, dialogue_turns); `characters[]` carries the registry fields; `chorus`, `background_song_note`.
- **Dialogue pipeline:** `integrations/tts/dialogue_synth.py` (`--turns-json` / `synth_dialogue_scene(turns, lang, out_dir)`); it reads each speaker's locked voice from `config/character_registry.json` (`tunnu.voice_profile.hi = hm_psi`, `diya.voice_profile.hi = hf_beta`), calls `emotion_timeline.extract_emotions` per turn and `lipsync_adapter.generate_visemes(..., lang="hi")` per turn, and emits a manifest with per-turn start/end timings. Example turns shape: `projects/blender-pilot/dialogue_smoke_turns.json`.
- **Emotion + lip-sync:** `integrations/blender/emotion_timeline.py`, `integrations/blender/lipsync_adapter.py` (33 ms visemes); renderer flags `--visemes` + `--emotions` per `integrations/blender/scene_renderer.py`.
- **Run contract / enums:** `projects/video-005/production-order.json`, `core/workflow/scene_contract.schema.json`, `config/render_realism.json` (keep v2-realism framework).
- **Prior-run scripts to adapt (READ, do not blindly reuse):** `projects/video-005/scripts/{make_scene_specs.py,gen_audio.py,render_shots.py,assemble.py,gen_manifest.py}` — they hardcode `hf_alpha` single-narrator; replace the narration step with `dialogue_synth.py` per scene and wire per-scene `--visemes` + `--emotions` into the render call. `projects/video-005/logs/render-summary.json` shows the v2 batch pattern (3 workers, ~2500 s total).
- **Validator (already passing, content-author):** `python3 projects/video-005/validate_storyboard_hi.py` → exit 0.

## Boundaries
- **Do NOT edit** `storyboard.json` or `script-hi.json` (they are the validated contract). If a renderer/dialogue constraint forces a text/field change, record a deviation and escalate — do not silently rewrite dialogue.
- **One speaker per scene = the on-screen lead.** Never synthesize a second speaker in a scene; never composite the other character into a shot. The echo (गूँज) is still NOT a character (golden light-ripple FX optional + SFX).
- **Hindi-only:** no `script-en.json`, no `narration.en`, no English voices.
- **Unchanged from v2:** 15 scenes × 13 s, lead rotation `T T T T T D D T T D T T D T D`, environments, actions, sfx keys/offsets/transitions, chorus at scene-012 & scene-014 (identical text, both tunnu), `background_song_note`, 14-point realism framework, no burned subtitles.
- **No static fallback:** all 15 shots are real Blender renders; retry failures, then record the gap.
- Stop at the approval package; do not upload. Not your job: changing story, Hindi, cast, or scene structure.

## Context digest
- **Run:** `bibhuti-20261229T144500Z`, project `video-005`, v3-dialogue content pass (run bibhuti-20261229T110114Z was v1-HI / v2-realism media). User added multi-character dialogue voices (`dialogue_synth.py`, per-character locked Kokoro HI voices in `character_registry.json`), narration-based emotion (`emotion_timeline.py`, `--emotions`), 33 ms lip-sync (`lipsync_adapter.py`) and confirmed regenerating video-005 Hindi with them.
- **What changed in content (v3-dialogue):** every scene is now spoken in first person by its on-screen lead via `dialogue_turns[]` (1 turn per scene, `{speaker, text}`), no third-person narrator, no `hf_alpha`. Per scene `voice_id`: `tunnu -> hm_psi` (scenes 001–005, 008, 009, 011, 012, 014), `diya -> hf_beta` (scenes 006, 007, 010, 013, 015). `narration.hi` == joined `dialogue_turns` text exactly (subtitle source). `run_id` updated to `bibhuti-20261229T144500Z`, `base_run_id` kept.
- **Dialogue text design:** one turn per scene (no multi-turn pauses) so the existing 13 s audio budget is unchanged; 24–31 Hindi words/scene (validator pace bound 1.4–2.55 words/s, all pass). तुम register, clean Devanagari, no Latin, no spoken onomatopoeia, correct gendered forms (तun्नू masc, दिया fem, पहाड़ी/आवाज़/गूँज fem). Echo words remain real quoted words (e.g. `'नमस्ते, पहाड़ी!'`).
- **Chorus:** identical 24-word chorus at scene-012 and scene-014, both lead `tunnu` / `hm_psi`; no lead-in text inside narration (visual cue only in `visual_description`).
- **Emotion expectations (for sanity-checking `--emotions`):** scene-003/004 curious (question clauses), scene-008 excited/cross on `'हट जाओ!'` then neutral/fall (action emo neutral), scene-009 sad (`उदास`), scene-010 happy/teach (`सुनो`, `मीठे बोलो`), scene-011 happy (`नमस्ते`, `सुंदर`), scene-013 happy (`नमस्ते`, `खिलखिलाई`), chorus happy.
- **Validator evidence (content-author, exact):** `python3 projects/video-005/validate_storyboard_hi.py` → exit 0:
  ```
  OK: 15 scenes, total 195.0s (3.25 min), target 3.25 min — duration within ±10%
  OK: HI-only shape — every scene has non-empty narration.hi (narration.en waived per production-order.language_override)
  OK: 3D scene contract — one character_id + characters[]==[lead], enum environment_id/action/transition, animation lip_sync:true, sfx LIB keys
  OK: cast = ['diya', 'tunnu'] (new; species presets + Kokoro HI voice_profile); clip length 12–16 scenes
  OK: Hindi narration pace within 1.4–2.55 words/s on every scene; no Latin letters, no आप, no spoken onomatopoeia
  OK: script-hi <-> storyboard 1:1 segment parity; chorus identical across repetitions; background_song_note present
  OK: topic.json ranked candidates with closest_treatment + MATERIAL differentiator
  ```
  Plus independent consistency check: 0 mismatches (15/15 scene `dialogue_turns` speaker == `character_id`, `voice_id` correct, joined turns == `narration.hi`, script segments == storyboard, chorus identical s012/s014, sum duration 195 s).
- **Prior open items carried over (unchanged):** D1 echo light-ripple FX omitted; D2 scene-005 bunny ear omitted; D4 Kokoro licence WARN; D11 planar reflection N/A on land scenes; D12 sky type; D5/D10 stylised-realistic look. QA pass 2 (v2-realism) verdict was READY with 34 PASS / 6 WARN / 0 FAIL.

## Failed approaches
- **Do NOT write two speakers into one scene's `dialogue_turns`** — the Blender renderer renders ONE character per shot and takes ONE visemes + ONE emotions timeline for that shot. Multi-character dialogue comes from alternating leads across scenes, not multiple speakers per scene.
- **Do NOT leave the old third-person narrator text in `narration.hi`** — `narration.hi` must equal `" ".join(t["text"] for t in dialogue_turns)`; the validator enforces `segments[].text == narration.hi`.
- **Do NOT add chorus lead-in words** like 'सब मिलकर गाओ!' / 'एक बार फिर से!' to narration — choruses must stay identical; those words are only visual cues in `visual_description`.
- **Do NOT reuse the old single-narrator scripts unchanged** (`gen_audio.py` / `make_scene_specs.py` hardcode `hf_alpha` and one wav per scene) — they will bypass per-character voices, per-turn emotion and per-turn visemes.
- **Do NOT split a scene into multiple `dialogue_turns` for the same lead without re-checking the 13 s budget** — `dialogue_synth` inserts 0.28 s pauses between turns and the old narration fit is tight (spoken up to ~12.3 s of 13 s).
- **Do NOT use Piper** or `validate-storyboard.py` (bundled validator requires `narration.en`); use Kokoro and `projects/video-005/validate_storyboard_hi.py`.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-005/storyboard.json` | v3-dialogue storyboard: 15 scenes, 195 s, per-scene `dialogue_turns[]`, `voice_id` hm_psi/hf_beta, `narration.hi` == joined turns, unchanged 3D scene contract/sfx/transitions/chorus | final |
| `projects/video-005/script-hi.json` | v3-dialogue Hindi master script: 15 dialogue segments (same text/turns as storyboard), dialogue[], characters[], chorus, background_song_note | final |
| `projects/video-005/topic.json` | ranked topic (unchanged) | final |
| `projects/video-005/validate_storyboard_hi.py` | HI-only storyboard validator (run with `python3 projects/video-005/validate_storyboard_hi.py` → exit 0) | final |
| `config/character_registry.json` | locked HI voices: tunnu `hm_psi`, diya `hf_beta` | reference |
| `integrations/tts/dialogue_synth.py`, `integrations/blender/emotion_timeline.py`, `integrations/blender/lipsync_adapter.py` | dialogue/emotion/viseme toolchain | reference |
| `_fleet/local/handoffs/06-content-author-to-media-producer.md` | this handoff | final |

## Acceptance criteria
- Every scene synthesized via `dialogue_synth.py` from its `dialogue_turns[]` with the correct locked voice (`tunnu hm_psi`, `diya hf_beta`); 15 dialogue WAVs fitted to 13.0 s each, per-turn visemes (33 ms) and per-turn emotion timelines emitted.
- Every shot re-rendered with its lead `character_id`, `--visemes` and `--emotions`; realism checks all applicable-true (v2-realism framework kept); no static/still substitute.
- `subtitles/hi.srt` has 15 cues whose text equals each scene's `narration.hi`; no burned captions.
- `renders/video-005-hi.mp4`: ~193.4 s (≥180 s), 1280x720 24 fps H.264 yuv420p + AAC 48 kHz, loudness ≈ -14 LUFS, TP safe, SFX track + ducked rhyming bed present (chorus lifts at scene-012/014).
- `asset-manifest.json` maps each scene to its dialogue turns/voice/wavs/visemes/emotions/clip/QA spec; `license-records.json` updated; `07-media-producer-to-qa-reviewer.md` written; ledger R9 updated.
- Nothing uploaded; approval gate stays closed.

## Open questions
- **Single vs multiple turns per scene:** content uses ONE turn per scene (safe for the 13 s budget and emotion extraction over full sentence clauses). If `dialogue_synth` output is too long for a scene, adjust Kokoro speed slightly per scene and record it as a deviation (as D3 did for scene-002) rather than rewriting text.
- **scene-012 / scene-014 chorus:** spoken by lead `tunnu` (`hm_psi`) like the rest of the dialogue; the bed still lifts clear at these two scenes per `background_song_note` — keep the voice + bed balance so the words stay intelligible.
- **Hindi gender-nuance WARN from QA pass 2 (पहाड़ी बोले)** unchanged in the chorus line; flag for QA if still considered a nuance.
