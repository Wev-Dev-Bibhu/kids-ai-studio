# Handoff: media-producer -> qa-reviewer

- **Task:** Independently review the rendered LIVE-CARTOON bilingual episode `video-004` ("Bobo, Ellie and the Puddle Trail") — child safety, bilingual EN+HI quality, live-motion verification, AV/loudness, subtitles, and licensing — and emit `projects/video-004/qa-report.json` + the human review package.
- **Status:** ready

## Objective
Run the automated QA checks and adjudicate the human-facing review package for the two rendered MP4s (`renders/video-004-en.mp4`, `renders/video-004-hi.mp4`, 178.4 s each) against the storyboard, asset manifest, and license records, and return a PASS/BLOCK recommendation to the studio-coordinator.

## Output format
- `projects/video-004/qa-report.json` — schema as in the qa-reviewer skill; must include per-check verdicts (child_safety, bilingual_en_hi, hindi_pronunciation, live_motion, av_sync, loudness, subtitles, licensing, storyboard_conformance), a `blockers[]` list, and an overall `verdict` (`PASS` | `BLOCK`).
- `projects/video-004/metadata/` — the human-facing review package the qa-reviewer skill prescribes (title/description/tags EN+HI etc. as that skill defines; do NOT publish or open the approval gate).
- One handoff file per receiver under `_fleet/local/handoffs/` (e.g. `04-qa-reviewer-to-studio-coordinator.md`) following `HANDOFF.template.md`, with required sections `Objective`, `Output format`, `Sources and tools`, `Boundaries`.
- Update your row in `_fleet/local/LEDGER.md`.

## Sources and tools
- `projects/video-004/asset-manifest.json` — single asset contract: per-scene keyframe/live clip/audio/subtitle paths, `animation{}` (model, frames 97, fps 16, steps 8, seed, motion_prompt, `live_i2v: true`, slow_factor 1.9794, motion_mean_abs_diff), `keyframe_recipe{}`, `narration_fit{}` (per-lang length_scale / spoken_seconds / wps), `render_quality`, `deviations[]` (7 entries — read them), `counts`.
- `projects/video-004/license-records.json` — original-rhyme-song records; checkers re-run PASS: `python3 .opencode/skills/music-and-licensing/scripts/check-licenses.py projects/video-004/license-records.json` → `OK: 2 assets documented`; `check-rhyming-song.py projects/video-004/asset-manifest.json` → `PASS`.
- `projects/video-004/storyboard.json` — source of truth (15 scenes × 12 s = 180 s; narration verbatim; transitions: fade scene-001, xfade scene-006/scene-011, fade scene-015, cut elsewhere). Storyboard validator re-run PASS (`OK: 15 scenes, total 180.0s`).
- Renders: `projects/video-004/renders/video-004-en.mp4` (178.400 s, 1920×1080 30 fps h264 yuv420p + AAC 48 kHz mono, −14.34 LUFS, TP −1.28 dBTP, 100.7 MB) and `renders/video-004-hi.mp4` (178.400 s, same format, −14.41 LUFS, TP −1.34 dBTP, 102.5 MB). `renders/render-summary.json`, `renders/render.log`.
- Provenance logs: `projects/video-004/keyframe-recipes.json`, `character-recipes.json`, `audio/voice-recipes.json`, `renders/live/i2v-recipes.json`, `assets/music/bed-envelope.json`, `subtitles/timeline.json`.
- Per-scene media: `images/scene-0NN.png` (15 keyframes, 1920×1080); `renders/live/scene-0NN_raw.mp4` (15 raw LTX I2V clips, 97f@16fps 768×448); `renders/_scenes/scene-0NN.mp4` (15 time-fitted 12.0 s @30 fps 1920×1080 clips — shared live base for both languages); `audio/{en,hi}/scene-0NN.wav` (30 clips, 12.00 s each, Piper en_US-lessac-medium / hi_IN-pratham-medium); `subtitles/{en,hi}.srt` (15 cues each, clean non-overlapping windows at xfade joins); `overlays/{en,hi}/scene-0NN.png` (pre-baked RGBA caption bands).
- Characters: `assets/characters/{bobo,ellie}/{ref-001.png,cutout-001.png,character.json}` (locked v1; bobo seed 4301 sky-blue #6EC5F5, ellie seed 4302 pink #FF9FD2); `assets/characters/cast.json` updated with `reference`/`cutout` paths (both now non-null).
- Background rhyming song: `assets/music/rhyming-song-bed.wav` (184 s original, deterministic `make-rhyming-song.py`) + `assets/music/rhyming-song-bed-mixed.wav` (pre-ducked/lifted mix summed under narration); envelope in `assets/music/bed-envelope.json` (duck base 0.18, chorus lift 0.45 ≈ +7.96 dB at scene-006/011/015, scene-012 swell 0.30 ≈ +4.44 dB, 0.5 s ramps; measured gaps: ducked −38.5 dB, lift −31.2 dB, swell −34.2 dB, voice ≈ −17 dB).
- Timeline: xfade 0.8 s into scene-006 (t=59.2) and scene-011 (t=118.4) → programme 178.4 s; scene starts s006 59.2, s011 118.4, s012 130.4, s015 166.4. Caption windows are trimmed to the clean (non-cross-dissolve) part of each scene; SRT gives cue 5 ends 59.200, cue 6 starts 60.000, cue 10 ends 118.400, cue 11 starts 119.200.

## Boundaries
- Do NOT upload, publish, or open/alter the human approval gate; stop at the review package + report.
- Do NOT regenerate media or edit renders/manifest/license records; report defects instead of patching them (re-render fixes go back to media-producer via the orchestrator).
- Do NOT delete or rewrite handoff files or prior ledger rows; append only.
- Stopping condition: `qa-report.json` + review package + handoff 04 written, ledger row updated; any blocker recorded as `MISSING:`/`BLOCK:` with evidence, not silently passed.
- Out of scope: creative re-authoring of script/storyboard (route to content-author), channel metadata policy decisions beyond the qa-reviewer skill.

## Context digest
- **This is a LIVE-CARTOON episode.** Every one of the 15 scenes is a genuine LTX-Video 2B image-to-video clip (ltxv-2b-0.9.8-distilled + t5xxl_fp8_e4m3fn_scaled, 97 frames @16 fps = 6.06 s, 8 steps, cfg 1.0, 768×448, seed = storyboard `i2v.seed_hint` 5001–5015), then time-fitted ~1.979× gentle slow (no loop) to 12.0 s @30 fps 1920×1080. `live_i2v: true` for 15/15; no still fallback anywhere; no I2V failures, no retries. Frame-diff motion metric 6.97–39.48 (lowest: scene-013 6.97, scene-007 8.32, scene-015 9.97) — QA should spot-check those three specifically for sufficient visible motion, and verify globally that nothing looks like a frozen still.
- **Keyframes are composites (deviation #1 in manifest).** SDXL DreamShaperXL_Lightning text2img could NOT render two distinct original species/anchor colours in one frame (scene-001 tests gave two elephants; puppy came out cream not sky-blue even with img2img). So each keyframe = SDXL setting-only background (seed 4400+N, 6 steps, cfg 2.0, 1280×720 → 1920×1080) + locked Bobo/Ellie RGBA cutouts (rembg) staged at storyboard left/right/centre with soft contact shadows. Consequence: characters hold their locked sitting/standing portrait pose in every keyframe rather than each scene's described pose; all motion comes from I2V. This is the main thing for a human reviewer to look at.
- **Bobo palette lock:** sky-blue fur #6EC5F5 achieved by deterministic hue-remap of SDXL cream fur (`build_characters.py::recolour_fur`); a cream chest patch/paws remain. **Ellie:** inner ears render pink, not the mint-green #70D6A5 accent (SDXL did not produce it).
- **Setting props:** puddles/sky-reflection, the little spring, and the scene-012 trunk-spray/rainbow appear only where the SDXL background rendered them (scene-004 clearly shows the sky-mirror puddle); scene-012's rainbow is in the background, not attached to Ellie's trunk. Flag as minor visual deviation, not a safety issue.
- **Timeline:** 15 × 12.0 s minus 2 × 0.8 s xfade = 178.4 s (−0.9 % vs 180 s target; within ±10 %).
- **Audio mix:** Piper narration per scene (EN `en_US-lessac-medium`, HI `hi_IN-pratham-medium`, verbatim storyboard text; per-scene adaptive length-scale EN 0.726–1.00, HI 0.612–1.08 to fit 12.0 s — HI scene-015 at 0.612, HI scene-003 at 0.66, EN scene-005 at 0.726 are the fastest; QA should listen for rushed/clipped Hindi and words lost to the pause trimming). Voice note: no leading silence beyond 0.2 s; sentence silence 0.15 s. Rhyming-song bed is pre-ducked then summed at unity under narration (amix normalize=0). Per-scene audio spot-check: all 15 scenes audible in both languages, mean −12.9 to −14.8 dB, no silent scene.
- **Subtitles:** ffmpeg here has no libass/drawtext, so captions are pre-baked RGBA bands overlaid after motion (both languages); sidecar SRTs carry the same clean windows. Devanagari shaping verified visually via Pillow 11.3 (`Devanagari Sangam MN.ttc`, no raqm but shaping correct); EN font Arial Rounded Bold. At xfade joins the outgoing band stops at cross-dissolve start and the incoming band starts at cross-dissolve end (verified: no double captions at 59.6 s / 60.4 s).
- **Voices license open item:** Piper engine is MIT, but the two per-voice `.onnx` model licence terms were not verified offline (no licence file shipped with local models) — recorded as an open item for the approval gate; the rhyming song + mixed bed are original (license_type `original`, both in `license-records.json`). No other music/SFX assets were used (manifest `music_and_sfx` has only the 2 bed entries, both `rhyming_song: true`, `ducked_under_narration: true`).
- **Environment:** ComfyUI 0.50.0 at 127.0.0.1:8188; ffmpeg 9.0.2; `.venv/bin/python` has rembg/onnxruntime/numpy/PIL; system `python3` 3.9.6 has PIL only. Run scripts from repo root.

## Failed approaches
- SDXL text2img for whole-scene keyframes — rejected: cannot bind two species/colours (two elephants for scene-001), puppy always cream; img2img recolour at denoise ~0.5 also failed to move fur to blue. → Switched to background-only SDXL + locked rembg cutout composites.
- PIL background keying (per-row backdrop colour interpolation + flood fill) for character isolation — failed: flood fill leaked into the subject; → installed `rembg` 2.0.61 into `.venv` (u2net model `~/.u2net/u2net.onnx`).
- `rembg` not installed originally; `python3` (3.9.6) lacks numpy — must use `.venv/bin/python` for any character/rembg work.
- Fixed sentence pauses in Piper fitting made length-scale sublinear (HI scene-006 stuck at 11.71 s, HI scene-003 plateaued 11.64 s at LS 0.618) → pause-aware fitting (sentence silence 0.15 s adjustable, 7 attempts, 11.7 s budget).
- First render attempt failed FFmpeg exit 234: xfade timebase mismatch (overlay output 1/30 vs concat 1/1000000) → added `settb=AVTB` before/after overlay; second run OK.
- First render cross-dissolved the two caption bands (double subtitles for 0.8 s at xfade) → overlay `enable` windows trimmed to clean scene time + SRT cues trimmed accordingly; re-rendered both languages.
- Scene-002 background SDXL job timed out client-side (300 s) while the machine was shared; re-run succeeded (bg_seed 4402). No final gap remains.
- `gen_manifest.py` first read character.json relative to the project dir → character fields null; fixed to read from repo root (bobo/ellie names, seeds, palettes now populated) and manifest regenerated.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| projects/video-004/renders/video-004-en.mp4 | Final EN render — 178.400 s, 1920×1080 30 fps h264 yuv420p + AAC 48 kHz mono, −14.34 LUFS, TP −1.28 dBTP | final |
| projects/video-004/renders/video-004-hi.mp4 | Final HI render — 178.400 s, same format, −14.41 LUFS, TP −1.34 dBTP | final |
| projects/video-004/asset-manifest.json | Asset contract: 15 scenes, 15/15 live_i2v, per-scene provenance, characters, voices, renders, subtitles, music+licenses, deviations | final |
| projects/video-004/license-records.json | Original license records for rhyming-song-bed.wav + rhyming-song-bed-mixed.wav | final |
| projects/video-004/images/scene-001..015.png | Composite SDXL backgrounds + locked cutouts, 1920×1080 | final |
| projects/video-004/renders/live/scene-001..015_raw.mp4 | Raw LTX-Video I2V clips (97f@16fps, 768×448) | final |
| projects/video-004/renders/_scenes/scene-001..015.mp4 | Time-fitted live clips (12.0 s, 30 fps, 1920×1080) | final |
| projects/video-004/audio/en/scene-001..015.wav | EN narration (Piper lessac), 12.00 s each | final |
| projects/video-004/audio/hi/scene-001..015.wav | HI narration (Piper pratham), 12.00 s each | final |
| projects/video-004/subtitles/{en,hi}.srt | Sidecar SRTs, 15 cues each, post-xfade clean windows | final |
| projects/video-004/overlays/{en,hi}/scene-001..015.png | Pre-baked RGBA caption bands (1920×1080) | final |
| projects/video-004/assets/music/rhyming-song-bed.wav | Original background rhyming song, 184 s | final |
| projects/video-004/assets/music/rhyming-song-bed-mixed.wav | Ducked (0.18) / lifted (0.45) / swell (0.30) mix summed under narration | final |
| projects/video-004/assets/music/bed-envelope.json | Bed gain envelope + final-timeline windows | final |
| projects/video-004/{keyframe-recipes,character-recipes,audio/voice-recipes,renders/live/i2v-recipes}.json | Stage provenance logs | final |
| projects/video-004/subtitles/timeline.json | Caption cue timeline (post-xfade) | final |
| projects/video-004/renders/{render.log,render-summary.json} | Render log + loudness summary | final |
| projects/video-004/scripts/{build_characters,gen_keyframes,i2v_batch,gen_audio,gen_music,gen_subtitles,render_video,gen_manifest}.py | Deterministic pipeline scripts | final |
| assets/characters/{bobo,ellie}/{ref-001.png,cutout-001.png,character.json} | Locked v1 character bibles + refs (bobo seed 4301, ellie seed 4302) | final |
| assets/characters/cast.json | bobo/ellie reference + cutout paths added | final |
| _fleet/local/handoffs/03-media-producer-to-qa-reviewer.md | This handoff | final |

## Acceptance criteria
- [ ] `qa-report.json` verdict present; every manifest asset list (keyframes, live raw clips, fitted clips, EN+HI audio, overlays, SRTs, music, renders) verified to exist and match the manifest paths.
- [ ] Live-motion check: sampled frames across each `renders/_scenes/scene-0NN.mp4` show real motion (not a still); scene-013 / scene-007 / scene-015 explicitly examined.
- [ ] Child-safety review of all 15 keyframes + sampled frames from both renders (ages 2-6, no scary/unsafe/derivative content; bobo/ellie originality note checked).
- [ ] Bilingual review: EN and HI narration both complete, no silent scene, Hindi text/audio pronunciation sanity (flag the fastest-paced HI scenes 015/003/014 if rushed).
- [ ] Subtitle review: 15 cues per language, text matches storyboard narration verbatim, no double-caption at xfade joins (59.2–60.0, 118.4–119.2 s), Devanagari legible.
- [ ] Audio: both renders ≈ −14 LUFS (measured −14.34 / −14.41), TP ≤ −1 dBTP (−1.28 / −1.34), rhyming song audible under narration with duck/lift envelope.
- [ ] Licensing: `check-licenses.py` and `check-rhyming-song.py` both PASS; voices-model licence open item escalated or accepted as documented gap.
- [ ] `04-qa-reviewer-to-studio-coordinator.md` exists with required sections; ledger R3 row updated.

## Open questions
- Voice model licence terms (Piper `en_US-lessac-medium`, `hi_IN-pratham-medium`) unverified offline — is the approval gate OK with this documented gap, or is a licence check required before publish?
- Character staging in keyframes is the locked portrait pose (composite tradeoff). Does the human reviewer accept this as "live cartoon" quality, or should a follow-up run attempt per-scene pose prompts with the locked cutouts / a character LoRA?
- Setting props (puddles, spring, trunk-spray rainbow in scene-012) depend on SDXL background output — scene-012's rainbow is in the background, not tied to Ellie's trunk. Acceptable as-is or flagged for re-generation?
