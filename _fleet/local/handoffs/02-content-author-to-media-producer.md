# Handoff: content-author -> media-producer

- **Task:** Build **video-005** (run `bibhuti-20261229T110114Z`) — **Hindi-only, realistic Blender 3D** — from `projects/video-005/storyboard.json`: 2 brand-new 3D characters (`tunnu`, `diya`), 15 single-lead Blender shots, Kokoro HI narration (one narrator `hf_alpha`), HI lip-sync visemes, cartoon SFX track, ducked background rhyming-song bed, `hi.srt` sidecar, final `projects/video-005/renders/video-005-hi.mp4`.
- **Status:** ready

## Objective
Turn the build-ready storyboard into a rendered Hindi 3D video: add the 2 new characters to `config/character_registry.json`, build their `.blend` files, generate Kokoro HI narration + visemes per scene, render ONE Blender 5.3.1 EEVEE shot per scene using exactly the storyboard's `character_id` / `environment_id` / `action{type,emotion,camera}` / `animation{body_action,facial_expression,lip_sync}` / `duration_seconds`, then assemble the 15 shots (4 xfades at 0.4 s) under the ducked rhyming-song bed + SFX with NO burned subtitles, and emit the asset manifest, license records, and `audio/sfx.wav` + `subtitles/hi.srt`.

## Output format
All under `projects/video-005/` (paths from `production-order.json -> asset_contract`):
- `scenes/<scene_id>.json` — one Blender scene spec (`core/workflow/scene_contract.schema.json` shape) per storyboard scene; `episode_id` = `VIDEO_005` (or `video-005`), `duration` = the scene's `duration_seconds`, `fps: 24`, `dialogue.language: "hi"`, `dialogue.voice_id: "hf_alpha"`, `dialogue.spoken_onomatopoeia: false`, `render.burn_subtitles: false`, `width: 1280`, `height: 720`, `samples: 16`. Copy `character_id`, `environment_id`, `action`, `animation` verbatim from the storyboard.
- `audio/<scene_id>.wav` (Kokoro HI, fitted to `duration_seconds`) + `audio/<scene_id>_visemes.json` (`lipsync_adapter.generate_visemes(wav, out_json, lang="hi")`).
- `clips/<scene_id>.mp4` (1280x720, 24 fps) + `clips/<scene_id>.qa.json` (Blender component QA).
- `audio/sfx.wav` (cartoon_sfx LIB keys scheduled at the storyboard's `sfx[].time_offset_s` / `gain`; see the per-scene SFX list in the storyboard).
- `assets/music/rhyming-song-bed.wav` (+ pre-ducked bed) built from the chorus below; `license-records.json`.
- `subtitles/hi.srt` sidecar only — **no burned-in caption band**.
- `renders/video-005-hi.mp4` (H.264 yuv420p + AAC 48 kHz; loudnorm ~-14 LUFS / TP -1).
- `asset-manifest.json` (per scene: scene_contract path, clip path, QA path, character_id, environment_id, action, animation, visemes, narration wav, render config; + background song, SFX, license, deviations).
- `license-records.json` (music bed, SFX synth, Kokoro voice — note any unverified terms as a documented WARN).
- Handoff `_fleet/local/handoffs/03-media-producer-to-qa-reviewer.md` per `HANDOFF.template.md`.

## Sources and tools
- **Storyboard (the contract):** `projects/video-005/storyboard.json` — 15 scenes, 13 s each, `narration.hi` only, full 3D scene contract, `character_cast`, `narration_voice`, `background_song_note`.
- **Master script:** `projects/video-005/script-hi.json` — segments mirror the storyboard 1:1 (same text); `characters[]` carries the registry fields; `chorus`, `background_song_note`.
- **Run contract:** `projects/video-005/production-order.json` (animation_direction, voice_direction, sfx_direction, subtitle_direction, scene_contract, asset_contract, duration_note).
- **Enums / schema:** `core/workflow/scene_contract.schema.json`; `integrations/blender/scene_renderer.py` (envs: meadow / magic_forest / pond / sunny_hill; actions: WALK_LOOP, RUN_LOOP, JUMP, WAVE, TALK_IDLE, LAUGH, THINK, SURPRISE, DANCE_LOOP, SIT_IDLE; emotions: happy, surprised, curious, sad, excited, neutral; cameras: WIDE_SHOT, MEDIUM_SHOT, CLOSE_UP, TRACKING_SHOT).
- **Character registry:** `config/character_registry.json` — add `tunnu` and `diya` before building. Registry entries (from `script-hi.json -> characters[]`):
  - `tunnu` — `character_id: "TUNNU_001"`, name `{"en":"Tunnu","hi":"टुन्नू"}`, `species_preset: "tiger"`, `primary_color "#FF9B4A"`, `secondary_color "#FFE9B8"`, `accent_color "#7A4A2B"`, `eye_color "#2E1C10"`, `scale 0.85`, `voice_profile {"hi":"hm_psi","lang":"hi","speed":0.96}` (en voice unused this run).
  - `diya` — `character_id: "DIYA_001"`, name `{"en":"Diya","hi":"दिया"}`, `species_preset: "bunny"`, `primary_color "#F7EBD7"`, `secondary_color "#FFB6D9"`, `accent_color "#70D6A5"`, `eye_color "#3A2416"`, `scale 0.82`, `voice_profile {"hi":"hf_beta","lang":"hi","speed":0.96}`.
- **Proven pattern to copy:** `projects/pilot-3d-001/run_pilot.py` (build → Kokoro → visemes → Blender shots → SFX → xfade → ducked bed → loudnorm) and `projects/pilot-3d-001/SC001.json`. `integrations/blender/character_builder.py`, `integrations/blender/scene_renderer.py`, `integrations/blender/lipsync_adapter.py`.
- **Voice:** Kokoro-82M (`integrations/tts/models/kokoro/kokoro-v1.0.onnx` + `voices-v1.0.bin`), `lang="hi"`, `speed 0.96`, narrator `hf_alpha` for ALL 15 scenes; post-process like `integrations/tts/kokoro_video004.py` (highpass ~75 Hz, warmth EQ, loudnorm I=-16 TP=-2 per scene; final mix I=-14 TP=-1). **Do NOT use Piper.**
- **SFX:** `integrations/tts/cartoon_sfx.py` — `LIB` keys only: `boing, hop, drip, bubble, pop, thump, wheee, splash, spray, squelch, sparkle, question`. The storyboard already schedules each cue (`time_offset_s`, `name`, `gain`).
- **Validator (HI-only shape):** `python3 projects/video-005/validate_storyboard_hi.py` (do NOT use `.opencode/skills/storyboard-planning/scripts/validate-storyboard.py` unmodified — it requires `narration.en`, which is waived this run).

## Boundaries
- **Hindi-only:** master = `script-hi.json`; no `script-en.json`; do NOT add `narration.en`. **One narrator voice `hf_alpha` for all 15 scenes** (the `voice_profile`s on the characters are registry/optional-future-dialogue only — do not switch voices per scene).
- **One lead character per shot.** `characters == [character_id]` in every scene; render exactly that one character. Never put both Tunnu and Diya in the same Blender shot (e.g. no paw/ear of the other character; in scene-005 the "bunny ear behind the bush" is atmosphere only — skip or keep as a bush sparkle if it risks reading as a second character). The **echo (गूँज) is NOT a character** — it is a soft golden light-ripple FX (optional) plus the `sparkle`/`boing` SFX; never build an "echo character".
- **No spoken onomatopoeia** in any narration/viseme text — the storyboard narration is already clean; do not edit narration. Quoted echo words ("नमस्ते, पहाड़ी!", "कौन है?", "हट जाओ!", "तुम बहुत सुंदर हो!") are real words, not SFX.
- **No burned subtitles:** `hi.srt` sidecar only; `render.burn_subtitles=false`.
- **No static fallback:** every scene is a real Blender 3D shot via `scene_renderer.py`; on failure retry, then record the gap.
- **Do not change** scene ids, order, `duration_seconds`, `character_id`, `environment_id`, `action`, or `narration.hi` without recording a deviation in the manifest + handoff (the storyboard and validator are aligned). If a rig limitation forces a different supported action, it must still be an enum value and be logged.
- **Duration:** sum of `duration_seconds` = **195.0 s** (3.25 min); 4 xfade joins of 0.4 s (after scene-008, scene-011, scene-012, scene-014) → ~**193.4 s** assembled — must stay ≥180 s.
- Stop at the approval package; do not upload.
- Not your job: rewriting story/Hindi, new characters, changing pillar/template.

## Context digest
- **Run:** `bibhuti-20261229T110114Z`, project `video-005`, Hindi-only override, realistic Blender 3D engine, stop-at-approval. Prior episodes: video-001 rhymes, video-002 educational, video-003 Zuzu & the Twinkling Star (moral), video-004 Bobo/Ellie puddle trail (discovery). **This pillar: `adventure & kindness`**; template `kindness-echo adventure`.
- **Story:** "टुन्नू और पहाड़ी की गूँज — मीठे बोलो, मीठा सुनो!" (Tunnu and the Hill's Echo — Speak Sweet, Hear Sweet!). Tunnu the tiger cub hears his "नमस्ते!" echoed back on Sunny Hill → searches → meets Diya the bunny in the Magic Forest → she explains the hill returns whatever you say → Tunnu shouts "ये मेरी पहाड़ी है! हट जाओ!" and the cross words come back → face falls, sits down sad (mild consequence) → Diya: "मीठे बोल दो, मीठा सुनो!" → Tunnu says "तुम बहुत सुंदर हो!" and the hill answers sweetly → joy jump → chorus ×2 → pond echo → takeaway: "जैसा बोलोगे, वैसा सुनोगे — मीठे बोलो, मीठा सुनो!"
- **Cast (2, new, ≤3):** `tunnu` (टुन्नू, tiger, masculine बाघ, orange/cream/brown, `#FF9B4A`) and `diya` (दिया, bunny, feminine खरगोश, cream/pink/mint leaf flower, `#F7EBD7`). Not zuzu/ducky/bobo/ellie. They alternate scene-by-scene: `T T T T T D D T T D T T D T D` (T=tunnu, D=diya).
- **Scene slate (15 × 13 s = 195 s; 419 narration words; 24–32 words/scene at 1.85–2.46 words/s):**
  | scene | lead | env | action / emotion / camera | transition-out | narration gist |
  |---|---|---|---|---|---|
  | scene-001 | tunnu | meadow | WALK_LOOP / happy / WIDE_SHOT | fade | hello + Wonder Meadow hook (title space upper third) |
  | scene-002 | tunnu | meadow | WAVE / happy / CLOSE_UP | cut | introduce Tunnu ("कहो — नमस्ते, टुन्नू!") |
  | scene-003 | tunnu | sunny_hill | WALK_LOOP / curious / TRACKING_SHOT | cut | climbs hill, calls "नमस्ते, पहाड़ी!", echo returns |
  | scene-004 | tunnu | sunny_hill | SURPRISE / surprised / MEDIUM_SHOT | cut | looks around, calls "कौन है?", echo returns |
  | scene-005 | tunnu | magic_forest | RUN_LOOP / curious / TRACKING_SHOT | cut | runs into Magic Forest, hears a giggle |
  | scene-006 | diya | magic_forest | JUMP / excited / MEDIUM_SHOT | cut | introduce Diya (hops out of bush, "कहो — नमस्ते, दिया!") |
  | scene-007 | diya | magic_forest | THINK / curious / MEDIUM_SHOT | cut | Diya realises: "वो तो पहाड़ी की गूँज है!" |
  | scene-008 | tunnu | sunny_hill | TALK_IDLE / neutral / MEDIUM_SHOT | **xfade** | cross words "हट जाओ!" echo back; face falls |
  | scene-009 | tunnu | sunny_hill | SIT_IDLE / sad / CLOSE_UP | cut | sits sad; Diya's voice off-screen: "पहाड़ी तो सिर्फ़ हमारे बोल लौटाती है" |
  | scene-010 | diya | sunny_hill | TALK_IDLE / happy / MEDIUM_SHOT | cut | Diya teaches: "मीठे बोल दो, मीठा सुनो!" |
  | scene-011 | tunnu | sunny_hill | JUMP / happy / MEDIUM_SHOT | **xfade** | gentle words come back sweet; happy jump |
  | scene-012 | tunnu | sunny_hill | DANCE_LOOP / happy / WIDE_SHOT | **xfade** | **CHORUS 1** (24 words, sung) |
  | scene-013 | diya | pond | LAUGH / happy / MEDIUM_SHOT | cut | pond echo across the water; Diya laughs |
  | scene-014 | tunnu | meadow | DANCE_LOOP / happy / WIDE_SHOT | **xfade** | **CHORUS 2** (identical 24 words, sung) |
  | scene-015 | diya | meadow | WAVE / happy / CLOSE_UP | fade | takeaway + goodbye ("जैसा बोलोगे, वैसा सुनोगे!") |
  All 10 action types, all 6 emotions, all 4 cameras, all 4 environments are exercised. Single-lead cast alternates as above.
- **Chorus / background rhyming song (gate condition):** `गूँज, गूँज, मीठी गूँज! / पहाड़ी बोले — सुनो, सुनो! / मीठे बोलो, मीठा पाओ, / प्यारी गूँज गुनगुनाओ! / आओ, आओ, साथ चलो, / मीठी बातें सब मिल बोलो!` — IDENTICAL narration text at scene-012 and scene-014 (no lead-in inside narration; "सब मिलकर गाओ!" / "एक बार फिर से!" are only visual cues in the description — do not add them to audio). Mix the bed DUCKED well under narration in every scene; **lift it clear at scene-012 and scene-014**, gentle small lift at scene-011 and scene-013; swell across the 4 xfade joins (after 008, 011, 012, 014); be back under narration at the start of scene-009, scene-013 and scene-015. Original deterministic composition (stdlib, music-and-licensing skill) + license record. QA verifies presence + ducking + license.
- **SFX:** each scene's `sfx[]` lists `{time_offset_s, name, gain}` with only LIB keys (`hop`, `sparkle`, `question`, `boing`, `pop`, `wheee`, `bubble`, `splash`). They sit on a separate `audio/sfx.wav` track; `question` marks the "who is that?" beats (scene-004, scene-007), `boing` the two echo bounces (scene-006 hop, scene-008 sharp echo).
- **Hindi notes for QA hand-off:** register `तुम` (no `आप`); `टुन्नू` masculine, `दिया` feminine, `पहाड़ी`/`आवाज़`/`गूँज` feminine; no Latin letters; no spoken onomatopoeia; all scene narration 1.85–2.46 words/s at 13 s.
- **Validation evidence (content-author):** `python3 projects/video-005/validate_storyboard_hi.py` — result reported by content-author in the run summary; HI-only shape (`narration.en` waived per `production-order.language_override`).

## Failed approaches
- **`validate-storyboard.py` (bundled) requires `narration.en`** → it FAILS on this HI-only storyboard by design. Use `projects/video-005/validate_storyboard_hi.py` (same checks + 3D contract + HI-only parity). Do not "fix" it by adding English narration.
- **Lead-in text inside chorus narration** (e.g. "सब मिलकर गाओ!" prefixed to one chorus scene) broke chorus-identity → chorus narration is now the identical 24-word chorus at scene-012 and scene-014. Do not add lead-ins to audio.
- **Old ComfyUI/LTX storyboard contract** (`camera.motion` pan/zoom, `character_motion[]`, `fx[]`, `layers`) is NOT this run — use the Blender scene contract (`character_id`, `environment_id`, `action{type,emotion,camera}`, `animation{body_action,facial_expression,lip_sync}`).
- **Reusing zuzu/ducky/bobo/ellie** blends/ids is forbidden this run (new characters per story).
- **Two characters in one shot** is not supported by the Blender renderer — the storyboard alternates Tunnu/Diya scene-by-scene; don't composite the other character in.
- **Do not use Piper** (deprecated); use Kokoro HI.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-005/topic.json` | ranked topic candidates; top = `tunnu-diya-hill-echo` (4.75/5, recommended), MATERIAL differentiator, 8 candidates | final |
| `projects/video-005/script-hi.json` | Hindi master script: 15 segments (same text/ids as storyboard), chorus, moral, safety_notes, characters[] (species_preset + colors + Kokoro HI voice_profile), narration_voice, background_song_note | final |
| `projects/video-005/storyboard.json` | 15-scene, 195 s, Blender-3D-contract storyboard (one lead + one env + action/animation enums + sfx + transition + motion_prompt per scene) | final |
| `projects/video-005/validate_storyboard_hi.py` | HI-only storyboard validator (run with `python3 projects/video-005/validate_storyboard_hi.py`) | final |
| `_fleet/local/handoffs/02-content-author-to-media-producer.md` | this handoff | final |
| `projects/video-005/production-order.json` | run contract (reference) | final |

## Acceptance criteria
- `config/character_registry.json` has new entries `tunnu` (tiger) and `diya` (bunny); `assets/characters/blender/tunnu.blend` and `diya.blend` built from it.
- 15 scene specs (`scenes/<scene_id>.json`) copy `character_id`, `environment_id`, `action`, `animation`, `duration` from the storyboard; render `1280x720@24fps`, `burn_subtitles=false`, `dialog.language="hi"`, `voice_id="hf_alpha"`.
- 15 narration wavs (Kokoro HI `hf_alpha`, fitted to 13.0 s each) + 15 visemes JSONs; every scene lip-syncs and acts per its enum.
- 15 Blender-rendered clips with component QA JSONs; no static fallback (record any retry/deviation).
- `audio/sfx.wav` uses only LIB keys at storyboard offsets; rhyming-song bed exists and is audibly ducked under narration, lifted at scene-012 and scene-014; `license-records.json` present.
- `renders/video-005-hi.mp4`: ~193.4 s (≥180 s), 1280x720 24 fps H.264 yuv420p + AAC 48 kHz, loudness ≈ -14 LUFS, no burned captions; `subtitles/hi.srt` sidecar.
- `asset-manifest.json` maps every scene to its spec/clip/QA/visemes/wav + render config and lists deviations; `03-media-producer-to-qa-reviewer.md` written per template; ledger row R2 updated.
- Nothing uploaded; approval gate stays closed.

## Open questions
- **Character voice vs narrator:** resolved — all 15 scenes use one narrator `hf_alpha` (quoted lines stay in narrator voice). If you deliberately choose per-character voices, record it as a deviation (it will change no text, only `voice_id`).
- **Echo FX:** the golden light-ripple is optional; if the renderer has no ripple prop, the `sparkle`/`boing` SFX + Tunnu's/Diya's reactions carry the beat — record that as a minor deviation if omitted.
- **scene-005 "bunny ear behind bush":** atmosphere only; drop it if it could be read as a second character in frame.
- **Kokoro HI `hm_psi`/`hf_beta` per-character voices** are not exercised on this episode (only `hf_alpha`), so no need to validate those voices for video-005.
