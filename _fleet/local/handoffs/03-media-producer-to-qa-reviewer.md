# Handoff: media-producer -> qa-reviewer

- **Task:** Build and independently verify **video-005** (`bibhuti-20261229T110114Z`) — Hindi-only, realistic **Blender 5.3.1 3D** episode — from the 15-shot storyboard, and adjudicate the review package (child safety, Hindi quality, 3D-motion/AV correctness, licensing).
- **Status:** ready
- **Render pass:** **v2-realism** — partial re-run (`bibhuti-20261229T134843Z`) of Phase 2 with the new 14-point realism framework (`config/render_realism.json` v1.0, profile `pixar_junior_realism_m5_16gb`). Content (script/storyboard) and audio/SFX/music/subtitles UNCHANGED and reused; character blends rebuilt with the updated `character_builder.py`; ALL 15 shots re-rendered with the updated `scene_renderer.py`; final render re-assembled with the unchanged audio.

## RE-RUN (v2-realism) results — 2026-12-29
- **Character blends rebuilt** with the updated PBR-realism `integrations/blender/character_builder.py` (`--spec config/character_registry.json --id <id>`): `assets/characters/blender/tunnu.blend` (265,883 B) + `assets/characters/blender/diya.blend` (259,293 B). Logs: `projects/video-005/logs/build-{tunnu,diya}.log`.
- **All 15 shots re-rendered** with the updated 14-rule `integrations/blender/scene_renderer.py` (3 workers, 1 wave, **all attempt=1, 0 failures, 2475 s total**; per-scene 424–629 s). Logs: `projects/video-005/logs/render-batch-realism.log`, `render-summary.json`, `render-scene-0NN.log`. Clips `projects/video-005/clips/scene-001..015.mp4` = 312 frames, 13.000 s, 1280x720, 24 fps, h264 yuv420p (1.09–2.11 MB) each; `.qa.json` rewritten by the new renderer with `decision=pass` and a `realism_checks` block (16 keys).
- **realism_checks per scene:** all 14 rules present: `procedural_noise`, `normal_maps`, `roughness_map`, `ambient_occlusion`, `hdri_sky` (`"procedural_hdri_multiple_scattering"` — Blender 5.3.1's renamed Nishita physical sky), `soft_shadows`, `planar_reflection`, `subsurface_scattering`, `particles` (28), `grass_tufts` (70), `motion_blur`, `color_grade`, `detailed_geometry`, `pbr_textures`, `emissive_bloom` = **true on all scenes**; `burn_subtitles:false` on all 15. **`planar_reflection` is false on the 10 sunny_hill/magic_forest scenes** (no water surface in those environments — not applicable); it is true on the 5 meadow/pond scenes (001,002,013,014,015). Manifest records `realism_checks` + `realism_all_applicable_true=true` + `realism_planar_reflection_applicable` per scene (D11).
- **Renderer samples fix re-applied (D9):** the updated `scene_renderer.py` had dropped the `render.samples` honouring line (Blender default TAA=64); re-added `scene.eevee.taa_render_samples = render.samples` (16) before rendering.
- **Final render re-assembled** (`projects/video-005/scripts/assemble.py`, same timing/xfade/loudnorm/mix; audio assets reused): `projects/video-005/renders/video-005-hi.mp4` = **193.416667 s (4642 frames)**, 1280x720 24 fps h264 yuv420p + AAC 48 kHz stereo, **-13.9 LUFS integrated, LRA 2.6, TP -2.4 dBFS** (identical to pass 1). No burned subtitles; sidecar `subtitles/hi.srt` only. Motion sanity: every clip 26/26 unique samples at 2 fps, nonzero frame-diff (1.1–9.8 mean) — no still/pan fallback.
- **Manifest updated:** `projects/video-005/asset-manifest.json` adds `rerun_id`, `render_pass: v2-realism`, `realism_framework` (version 1.0, profile, 14 rules + settings), per-scene `realism_checks`/`realism_all_applicable_true`/`realism_planar_reflection_applicable`/`realism_burn_subtitles`, and deviations **D10** (realism re-render), **D11** (planar reflection N/A on dry envs), **D12** (HDRI sky type reported as multiple_scattering).
- **Checkers (re-run after manifest update):** `check-licenses.py license-records.json` -> OK 4 assets; `check-rhyming-song.py asset-manifest.json` -> PASS (2 beds); `validate_storyboard_hi.py` -> exit 0. License records unchanged/valid (audio + bed + SFX reused; no new media assets).
- QA focus for this pass: verify the `realism_checks` block in every `.qa.json` (all applicable true, burn_subtitles false), re-verify 3D motion + AV + Hindi + licensing as before, and adjudicate D10–D12 (especially spacing planar_reflection N/A on sunny_hill/magic_forest). Previous D1–D9 remain in the manifest (D9 wording updated).

## Objective
Independently review `projects/video-005/renders/video-005-hi.mp4` + its 15 rendered Blender 3D shots, Kokoro HI narration, visemes, SFX, ducked rhyming-song bed, `hi.srt` sidecar, `asset-manifest.json` and `license-records.json`, and produce `projects/video-005/qa-report.json` + `projects/video-005/metadata/` per the QA process (verdict READY/BLOCKED).

## Output format
- `projects/video-005/qa-report.json` — verdict, per-check PASS/WARN/FAIL with independent evidence, deviations adjudicated.
- `projects/video-005/metadata/` — metadata + thumbnail per publishing-prep (Hindi-only: `description_hi`, `made_for_kids=true`, synthetic-media policy decision recorded).
- `_fleet/local/handoffs/04-qa-reviewer-to-studio-coordinator.md` per `HANDOFF.template.md`.
- Ledger row R3 -> done with artifact paths; do NOT upload; approval gate stays closed.

## Sources and tools
- **Contract:** `projects/video-005/storyboard.json`, `projects/video-005/production-order.json`, `_fleet/local/handoffs/02-content-author-to-media-producer.md`.
- **Deliverables:**
  - `projects/video-005/renders/video-005-hi.mp4` — final render.
  - `projects/video-005/clips/scene-001..015.mp4` + `.qa.json` — 15 Blender shots + component QA.
  - `projects/video-005/scenes/scene-001..015.json` — scene-contract specs.
  - `projects/video-005/audio/scene-001..015.wav` + `_visemes.json`, `audio/sfx.wav`, `audio/sfx-schedule.json`, `audio/narration-fit.json`.
  - `projects/video-005/assets/music/{rhyming-song-bed.wav,rhyming-song-bed-mixed.wav,bed-envelope.json}`.
  - `projects/video-005/subtitles/hi.srt` (sidecar only; `hi.srt.meta.json` has cue meta) — NO burned captions.
  - `projects/video-005/asset-manifest.json`, `projects/video-005/license-records.json`.
  - `projects/video-005/scripts/` — `make_scene_specs.py`, `gen_audio.py`, `render_shots.py`, `gen_music.py`, `gen_sfx.py`, `gen_subtitles.py`, `assemble.py`, `gen_manifest.py`.
  - `projects/video-005/logs/` — per-scene `render-scene-0NN.log`, `render-summary.json`, `assemble-ffmpeg.log`.
- **Characters:** `config/character_registry.json` entries `tunnu` (TUNNU_001, tiger) + `diya` (DIYA_001, bunny); blends `assets/characters/blender/tunnu.blend` + `diya.blend`.
- **Checkers to re-run independently:**
  - `python3 .opencode/skills/music-and-licensing/scripts/check-licenses.py projects/video-005/license-records.json` -> OK 4 assets.
  - `python3 .opencode/skills/music-and-licensing/scripts/check-rhyming-song.py projects/video-005/asset-manifest.json` -> PASS (2 beds).
  - `python3 projects/video-005/validate_storyboard_hi.py` -> exit 0 (HI-only shape; do NOT run the bundled `validate-storyboard.py`, it requires `narration.en` which is waived this run).
- **Read the manifest's `deviations` (9) and `license-records.json -> warnings` first.**

## Boundaries
- **Review only** — do not re-render, do not edit deliverables, do not upload, do not open the approval gate.
- Hindi-only run: `narration.en` is intentionally absent (override in production-order); do not fail for missing English.
- Do not substitute bundled `validate-storyboard.py` (fails on HI-only by design).
- Do not delete any `_fleet/` handoff files or prior ledger rows.
- If you find a blocking defect, write it in `qa-report.json` + your handoff; return to the orchestrator — do not fix media yourself.

## Context digest
- **Run/scope:** video-005, run `bibhuti-20261229T110114Z`, Hindi-only (user override), **realistic Blender 5.3.1 EEVEE 3D** engine (NOT ComfyUI/LTX), stop-at-approval. Story: "टुन्नू और पहाड़ी की गूँज — मीठे बोलो, मीठा सुनो!" (kindness-echo). Cast: new `tunnu` (tiger, `#FF9B4A`, hm_psi registry voice) and `diya` (bunny, `#F7EBD7`, hf_beta registry voice), alternating one lead per shot (T T T T T D D T T D T T D T D).
- **Render facts (measured):** `renders/video-005-hi.mp4` = 193.417 s (4642 frames), 1280x720, 24 fps, h264 yuv420p + AAC 48 kHz stereo 192k; loudness **-13.9 LUFS integrated, TP -2.4 dBFS, LRA 2.6**; programme = 15×13.0 s minus 4×0.4 s xfades = 193.4 s; fade-in 0.5 s / fade-out 0.7 s; xfade joins into scene-009/012/013/015 (outgoing scene-008/011/012/014); hard cuts elsewhere. **No burned-in subtitles** (verify on frames; `subtitles/hi.srt` = 15 cues, narration verbatim, final timeline).
- **All 15 shots are real Blender renders:** `clips/scene-001..015.mp4` each 312 frames / 1280x720 / 24 fps / 13.0 s, component QA `decision=pass`, `lip_sync=true`, `burn_subtitles=false`; lead/env/action/emotion match the storyboard exactly (see manifest `scenes[]`). One lead character per shot; no static fallback. Rendering was done with `integrations/blender/scene_renderer.py`; the renderer was updated to honour `render.samples` (set `scene.eevee.taa_render_samples = 16`, default 64) — deviation D9.
- **Narration:** Kokoro-82M Hindi voice `hf_alpha`, `lang='hi'`, speed 0.96 for 14 scenes; scene-002 nudged to 1.04 to fit 13.0 s (spoken 12.22 s) — D3. Per-scene wav 13.000 s, 0.2 s lead-in, loudnorm I=-16 TP=-2 per scene; visemes = `lipsync_adapter.generate_visemes(..., lang='hi')` acoustic fallback (Rhubarb is EN-only), 90–117 cues/scene. Per-scene overall mix RMS -16.2..-17.6 dBFS (all scenes audible).
- **Background rhyming song:** original deterministic bed (`make-rhyming-song.py`, C major 100 BPM, 200 s) + pre-ducked mixed copy (`gen_music.py`): base 0.18 (~-39 dBFS, ~23 dB under voice -16 dBFS), **chorus lift 0.45 at scene-012 (142.2–154.8) and scene-014 (167.8–180.4) -> -30.3 dBFS (+8.7 dB)**, gentle 0.30 at scene-011 (129.6–142.6) and scene-013 (155.8–167.8) -> -33.9 dBFS, short join swells at the 4 xfade joins, 0.4 s ramps; back under at start of scene-009, scene-013 (lift starts 155.8), scene-015 (lift ends 180.4). Verified present in the final mix (least-squares gain ~0.8–1.0, corr 0.07–0.19 across all windows). License: `original` (record + inline manifest record).
- **SFX:** separate `audio/sfx.wav` (193.4 s, 41 cues, peak 0.234, `audio/sfx-schedule.json`), only cartoon_sfx LIB keys at storyboard `time_offset_s`/`gain` mapped to the final timeline. Original (numpy synth). No spoken onomatopoeia.
- **Deviations to adjudicate (9 in manifest):** D1 echo golden light-ripple FX not rendered (SFX + reactions carry it); D2 scene-005 bunny ear behind bush omitted (one lead per shot); D3 scene-002 Kokoro speed 1.04; D4 Kokoro-82M model/voice licence terms unverified offline (WARN); D5 characters built procedurally from registry (no reference-image files); D6 sidecar subtitles only; D7 engine/resolution/samples; D8 wave-1 re-render of scenes 001–004 (concurrent-batch interruption; all verified 312 frames/QA pass); D9 scene_renderer samples fix.
- **Audio-format note:** narration wavs are mono 48 kHz; final mix is stereo 48 kHz AAC 192 kbps. Bed is 22050 Hz mono source, resampled to 48 kHz in assembly.
- **Open items for gate:** accept composite/procedural "realistic 3D junior" look (procedural character builder, no external assets)? accept echo FX omitted (D1)? accept Kokoro licence WARN (D4)? Hindi ASR with whisper-base still has the known Perso-Arabic limitation — do register/gender/Devanagari/rhyme checks programmatically as prior runs.

## Failed approaches
- **Two concurrent render batches + `rm -rf` of Blender temp frame dirs:** killed/invalidated in-flight frames, caused `ffmpeg: Error opening input ... f_%04d.png` (exit 254) and duplicate writers on the same clip. Fix: kill all, clean partials, one detached batch (`nohup … & disown`), never touch `/var/folders/.../T/blender_frames_*` while rendering.
- **Background `tools.shell` job was not reliable for long renders** (got interrupted/competed). Use `nohup … & disown` + a foreground wait loop.
- **Scene renderer ignored `render.samples`** (EEVEE default 64 → ~0.9 s/frame solo, 287 s per shot). Setting `scene.eevee.taa_render_samples = 16` cut it to ~3.5–4 min/scene with 3 workers; 11 scenes in 1060 s.
- **ffmpeg filtergraph label bug:** `f"[{acur}]aresample..."` produced `[[ax14]]aresample` → "No option name near '48000'". Correct form is `f"{acur}aresample=...,aformat=channel_layouts=stereo[nar]"` then `[nar][bed][sfx]amix=...`.
- **Kokoro `hf_alpha` with `lang='hi'`** works (24 kHz output, ~2.5 s/scene). Do not use Piper.
- **Bundled `validate-storyboard.py`** requires `narration.en` → fails HI-only by design; use `projects/video-005/validate_storyboard_hi.py`.
- **Don't assume `assets/music` bed is 48 kHz** — it's 22050 Hz mono; resample explicitly in the filtergraph.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-005/renders/video-005-hi.mp4` | final Hindi render, 193.417 s, 1280x720 24 fps, h264 yuv420p + AAC 48 kHz, -13.9 LUFS, TP -2.4 (v2-realism) | final |
| `projects/video-005/clips/scene-001..015.mp4` + `.qa.json` | 15 Blender 3D shots (312 frames each) re-rendered with 14-rule realism framework + component QA (pass, realism_checks) | final |
| `projects/video-005/scenes/scene-001..015.json` | 15 scene-contract specs (VIDEO_005, hi, hf_alpha, burn_subtitles=false) | final |
| `projects/video-005/audio/scene-001..015.wav` + `_visemes.json` | Kokoro HI narration (13.000 s each) + HI visemes | final |
| `projects/video-005/audio/sfx.wav`, `sfx-schedule.json` | cartoon SFX track, 41 cues, 193.4 s | final |
| `projects/video-005/audio/narration-fit.json` | per-scene spoken seconds / speed / viseme cue counts | final |
| `projects/video-005/assets/music/rhyming-song-bed.wav` | required background rhyming song (original, 200 s, deterministic) | final |
| `projects/video-005/assets/music/rhyming-song-bed-mixed.wav` | pre-ducked/lifted bed used in the render | final |
| `projects/video-005/assets/music/bed-envelope.json` | gains, lift windows, timeline, xfade joins | final |
| `projects/video-005/subtitles/hi.srt` (+ `.srt.meta.json`) | Hindi subtitle sidecar only (15 cues); NOT burned | final |
| `projects/video-005/asset-manifest.json` | per-scene specs -> clips/QA/visemes/wav + music/SFX + licenses + deviations | final |
| `projects/video-005/license-records.json` | 4 assets + warnings (Kokoro terms unverified) | final |
| `projects/video-005/scripts/*.py` | reproducible pipeline (specs, audio, shots, music, sfx, srt, assemble, manifest) | final |
| `projects/video-005/logs/` | per-scene render logs, `render-summary.json`, `assemble-ffmpeg.log` | final |
| `config/character_registry.json` | added `tunnu` + `diya` entries | final |
| `assets/characters/blender/tunnu.blend`, `diya.blend` | PBR-realism character blends, rebuilt with the updated character_builder.py (2026-12-29 19:19) | final (v2) |
| `integrations/blender/scene_renderer.py` | 14-rule realism renderer; `render.samples` honouring re-applied (taa_render_samples=16) | final (v2) |
| `_fleet/local/handoffs/03-media-producer-to-qa-reviewer.md` | this handoff | final |

## Acceptance criteria
- [ ] `qa-report.json` verdict + per-check evidence; every manifest `deviations` item (D1–D9) adjudicated.
- [ ] Independent verify: 193.4 s ±0.1 s, 1280x720 24 fps h264 yuv420p + AAC 48 kHz, loudness ≈ -14 LUFS (≥ -16), TP ≤ -1.
- [ ] Independent verify: all 15 clips are Blender-rendered (312 frames, QA pass, frame-diff motion non-zero, one lead/environment/action per storyboard), no still fallback.
- [ ] Independent verify: 15 narration wavs non-silent + visemes present; per-scene audio audible; no spoken onomatopoeia; Hindi register तुम / gender / Devanagari / chorus identical at scene-012 & scene-014.
- [ ] Independent verify: rhyming-song bed present in final mix, ducked under narration base, lifted clear at scene-012 & scene-014, gentle at scene-011 & scene-013, back under at scene-009/013/015 starts; license record valid.
- [ ] Independent verify: no burned-in subtitles (frame inspection); `subtitles/hi.srt` 15 cues match narration verbatim.
- [ ] `check-licenses.py` and `check-rhyming-song.py` pass; Kokoro licence WARN noted.
- [ ] v2-realism: every `.qa.json` carries `realism_checks` (all applicable true, burn_subtitles false); `planar_reflection` N/A accepted on sunny_hill/magic_forest (D11); `hdri_sky` reported as `procedural_hdri_multiple_scattering` (D12); D10 realism re-render accepted.
- [ ] `metadata/` package built (Hindi-only: `description_hi`, made_for_kids=true, synthetic-media policy); ledger R3 done; `04-qa-reviewer-to-studio-coordinator.md` written; nothing uploaded; approval gate closed.

## Open questions
- Accept the procedural Blender "realistic 3D junior" look (registry-driven characters, environment built by `scene_renderer.py`) as the realistic-3D deliverable?
- Accept D1 (echo light-ripple FX omitted; SFX + reactions carry the echo beat)?
- Accept D4: Kokoro-82M model/voice-pack licence terms unverified offline (recorded as `original` synthetic output with tool named + WARN)?
- Duration 193.417 s vs storyboard target 195.0 s: 4 xfades (0.4 s) shorten the programme to 193.4 s, inside the 180–300 s band and within ±1% of target — confirm acceptable.
- Scene-002 narration speed 1.04 (vs 0.96) — minor, confirm acceptable.
