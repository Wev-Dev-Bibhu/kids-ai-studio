# Handoff: content-author -> media-producer

- **Task:** Build and render video-004 (second WonderTales World episode, **LIVE CARTOON**, bilingual EN+HI, 16:9) from the approved topic, English master + Hindi transcreation scripts and the live-I2V storyboard (15 scenes × 12 s = 180 s).
- **Status:** ready

## Objective
Generate, for run `bibhuti-20261225T145020Z`, one ComfyUI SDXL keyframe + one LTX-Video image-to-video live clip per storyboard scene, EN and HI Piper narration per scene, the ducked original rhyming-song bed, and two rendered films (`video-004-en.mp4`, `video-004-hi.mp4`) sharing the same live video track — driven entirely by `projects/video-004/storyboard.json`, with no further creative input.

## Output format
Produce into `projects/video-004/` per `production-order.asset_contract`:
- `images/{scene_id}.png` — 15 SDXL keyframes (`scene-001`…`scene-015`), 16:9, 1920×1080 (or 768×448 gen then upscale), from `visual_description` + the cast prompts/seeds.
- `renders/live/{scene_id}_raw.mp4` — raw LTX-Video I2V clip per scene: **97 frames @16 fps = 6.06 s**, `--steps 8 --width 768 --height 448 --seed <i2v.seed_hint>` and `--prompt "<motion_prompt>"` (verbatim).
- `renders/_scenes/{scene_id}.mp4` — time-fitted live clip: ~1.98× gentle slow (97f→12.0 s) resampled to 30 fps, upscaled to 1920×1080. No hard loops; if a clip cannot reach 12 s within ~2× slow, flag it — do NOT substitute a pan/zoom still.
- `audio/en/{scene_id}.wav` (Piper `en_US-lessac-medium`) from `narration.en`; `audio/hi/{scene_id}.wav` (Piper `hi_IN-pratham-medium`) from `narration.hi`.
- `assets/music/rhyming-song-bed.wav` (+ license record) — original, deterministic instrumental from the chorus in `background_song_note`; ducked under narration, lifted clear at scene-006 / scene-011 / scene-015 (+ light swell at scene-012).
- `subtitles/en.srt` + `subtitles/hi.srt` (sidecars; burn-in pre-baked/overlaid if this ffmpeg lacks libass).
- `renders/video-004-en.mp4` + `renders/video-004-hi.mp4` — H.264 yuv420p + AAC 48 kHz, 1920×1080, 30 fps, 180 s, ~−14 LUFS.
- `asset-manifest.json` (per scene: keyframe, raw + fitted live clip, `animation{model, frames, fps, steps, width, height, seed, motion_prompt, live_i2v: true}`, audio paths, transition) and `license-records.json`.

## Sources and tools
- **Build contract (single source of truth):** `projects/video-004/storyboard.json`. Per scene read: `duration_seconds` (12), `characters[]`, `environment`, `visual_description` (still frame), `narration.en`, `narration.hi`, `transition`, `camera{motion,strength,focus}`, `character_motion[]`, `fx[]`, `motion_prompt`, `i2v{frames,fps,seed_hint}`, `assets{}`. Top-level: `character_cast` (prompts + seeds), `props`, `background_song_note`, `animation_direction`.
- **Voice text:** `script-en.json` (`segments[]`, EN master) and `script-hi.json` (`segments[]`, HI transcreation, register `तुम`, same ids seg-01…seg-15). Storyboard `narration.en/.hi` are identical to the segment texts.
- **Run contract:** `projects/video-004/production-order.json` — `scene_animation_contract.required_fields`, `animation_direction.toolchain` (`integrations/comfyui/studio_gen.py`, `integrations/comfyui/animate_i2v.py`, ComfyUI at 127.0.0.1:8188), `asset_contract`, provenance contract, palette, "no static-image-motion fallback".
- **Character anchors:** `assets/characters/cast.json` — `bobo` (seed 4301) and `ellie` (seed 4302) were ADDED by content-author; use those prompts/seed unchanged for every keyframe. Style suffix + negative in `cast.json.style`.
- **Topic rationale / visual FX:** `projects/video-004/topic.json`, `assets/style-guide.md` (Style #5).
- **Prior-run shape (contract only):** `projects/video-003/`, `_fleet_prev/video-003-run/` (HI-only, still images — do NOT reuse its pipeline shape; this run is live I2V + bilingual).
- **Note:** `~/Downloads/wondertales_world_ai_agent_brief.md` was NOT found on disk this run (`MISSING`); all needed universe/palette/cast data came from `production-order.json`, `assets/style-guide.md` and `assets/characters/cast.json`.

## Boundaries
- Cast is locked at 2 characters: `bobo` (sky-blue puppy) and `ellie` (pink baby elephant). Do not add Zuzu/Tiko or other roster characters; do not change colours/species between scenes.
- The puddles, the bubbling spring and the trunk-spray rainbow are scenery/FX, not characters.
- No still-image pan/zoom fallback; if an I2V clip fails, retry once with adjusted seed/prompt, then record the gap and flag the scene.
- Bilingual both languages complete (no waiver). Subtitles sidecar; do not invent narration text — use storyboard narration verbatim.
- Original assets only (original characters/music/lyrics); no logos/copyrighted designs.
- Stop when media is produced and rendered; `qa-reviewer` is the next owner. No publish/upload — approval gate is closed.

## Context digest
- Run `bibhuti-20261225T145020Z`, project video-004, second WonderTales World episode, first **live-cartoon** (I2V) and first bilingual episode since video-001. Prior: v001 rhymes EN+HI, v002 educational HI-only, v003 moral story HI-only ("Zuzu and the Twinkling Star").
- **Pillar = "discovery & adventure"** (varied from all prior). Template = "discovery-trail". **Topic:** EN "Bobo, Ellie and the Puddle Trail — Splish! Splash!" / HI "बोबो, एली और पोखरों की पगडंडी — छपाक! छपाक!" — after rain, Bobo finds the sky inside a puddle; he and Ellie follow the puddle trail to the top of a little hill, hear "drip-drop", discover a bubbling spring, learn puddles come from rain water flowing down from the hill, Ellie sprays her trunk and a tiny rainbow appears. Original; not a repeat of video-003 (no star, no night, fresh cast, daytime).
- **Cast (2, ≤3):** `bobo` — sky-blue puppy (#6EC5F5), cream muzzle/paws, floppy ears, seed 4301; `ellie` — soft-pink baby elephant (#FF9FD2), mint inner ears, curly trunk, seed 4302. Both added to `assets/characters/cast.json`. Hindi grammar: बोबो masculine (पिल्ला), एली feminine (हथनी).
- **Story structure / 15 scenes × 12 s = 180 s** (target 3 min, 0% drift; band 180–300 s): 1 greeting → 2 Bobo + puddle → 3 Ellie → 4 "the sky is in the puddle!" → 5 puddle trail → 6 **CHORUS 1 (xfade)** → 7 trail stops → 8 drip-drop, ears up → 9 the little spring → 10 discovery-rhyme → 11 **CHORUS 2 (xfade)** → 12 trunk fountain + tiny rainbow → 13 takeaway → 14 back down, sky still in the puddle → 15 **CHORUS 3 + goodbye (fade)**.
- **Live-animation timeline:** all scenes are exactly 12 s so one 97-frame LTX clip (6.06 s @16 fps) time-fits at ~1.98× slow — inside the production-order ~2× limit; do not extend a scene past 12 s. Scene motion arc: hop/splash, tail wag, ear flop, trunk wave/walk, dance, spring bubbles, trunk-spray fan + rainbow, wave goodbye. Transitions: fade at scene-001, xfade at scene-006 and scene-011, fade at scene-015, cut elsewhere.
- **Background rhyming song (gate):** chorus is identical at seg-06/seg-11/seg-15 — EN "Puddle, puddle, splishy-splash! / Hop in the middle — splash, splash, splash! / Puddle, puddle, sky so blue, / Bobo and Ellie splash with you!"; HI "पोखर, पोखर, छल-छल-छल! / कूदो बीच में, छप-छप-छप! / ऊपर नीला आसमान, / बोबो-एली का मस्ती-गान! / आओ, आओ, साथ चलो, / छपाक-छपाक मस्ती करो!". Mix instrumental bed ducked ~−14 to −16 LUFS under narration; lift ~8 dB clear at scene-006 (0:60–1:12), scene-011 (2:00–2:12), scene-015 (2:48–3:00), light swell at scene-012 (2:12–2:24). Scene N starts at (N−1)×12 s. License record required.
- **Pacing:** spoken segments EN ≈2.3–2.6 words/s, HI ≈2.2–2.5 words/s; the 3 chorus segments are sung/slower (~1.7–1.9 w/s) — that is intentional, leave room for sing-along.
- **Validation:** this harness had NO shell/python3, so the real validator could not be executed; a JS replica of `validate-storyboard.py` over the on-disk values returns `OK: 15 scenes, total 180.0s` and `OK: duration within 10% of 3 min target`. If you have a shell, please re-run `python3 .opencode/skills/storyboard-planning/scripts/validate-storyboard.py projects/video-004/storyboard.json projects/video-004/script-en.json` to confirm.

## Failed approaches
- No shell / no `python3` / no filesystem in Code Mode `execute` (fetch also blocks `file://`); the Atlas browser bridge only reads a file:// tab in 6000-char windows, too small for a 35 KB JSON parse. Do not burn time trying to run the validator without a shell — re-run it once from media-producer/QA if available.
- `~/Downloads/wondertales_world_ai_agent_brief.md` missing (also missing for video-003) — don't wait on it; use production-order + style-guide + cast.json.
- Subagent spawning from content-author is depth-limited in this harness.
- Do not design scenes > 12 s: a 97-frame LTX clip covers at most ~12.1 s at 2× slow; splitting was avoided by planning 15 × 12 s.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-004/topic.json` | ranked candidates (8); recommended `bobo-ellie-puddle-trail`, pillar "discovery & adventure" | final |
| `projects/video-004/script-en.json` | English master script, 15 segments, 442 words (excl. standalone dashes), chorus rhyme_group | final |
| `projects/video-004/script-hi.json` | Hindi transcreation, 15 segments keyed identically, register `तुम`, 416 words | final |
| `projects/video-004/storyboard.json` | 15-scene plan §8 contract + full live-I2V contract (camera, character_motion, fx, motion_prompt, environment, i2v hints) | final |
| `assets/characters/cast.json` | added `bobo` (seed 4301) and `ellie` (seed 4302) anchors | final |
| `projects/video-004/production-order.json` | run contract (read-only) | final |
| `_fleet/local/handoffs/02-content-author-to-media-producer.md` | this handoff | final |

## Acceptance criteria
- 15 keyframes (`images/scene-001.png`…`scene-015.png`) + 15 raw I2V clips + 15 fitted 12.0 s live clips at 1920×1080 / 30 fps; every scene is live-I2V sourced (`live_i2v: true` in manifest).
- 15 EN + 15 HI narration clips from storyboard narration verbatim, each timed to 12 s.
- Original ducked `assets/music/rhyming-song-bed.wav` with license record; lifts at scene-006/011/015.
- `renders/video-004-en.mp4` and `renders/video-004-hi.mp4`: 1920×1080, 30 fps, H.264 yuv420p + AAC 48 kHz, 180 s (±10%), transitions exactly as declared (fade / xfade / cut), ~−14 LUFS.
- `asset-manifest.json` + `license-records.json` complete; each scene_id maps to keyframe, live clip, audio_en, audio_hi, transition, animation block.
- Character identity consistent (Bobo sky-blue puppy; Ellie pink elephant) across all 15 scenes; original assets only.

## Open questions
- Confirm `bobo`/`ellie` anchors in `cast.json` look right on the first keyframe before batch-running all 15 (two-character consistency is the main visual risk; no reference images exist for them — consider generating one style-ref each).
- Background-song generator: use the music-and-licensing skill's deterministic stdlib bed from the chorus; if unavailable, synthesize from the chorus metre and record as original.
- Subtitle burn-in availability on this ffmpeg (no libass per prior notes) — use sidecars + pre-baked overlay if needed.
- Project-context append: the project-context guard blocked both `edit` and `write` on `~/.config/opencode/project-context/kids-ai-studio-2be35d79/kids-ai-studio_CONTEXT.md` and content-author had no shell for `cat >>` — orchestrator (or whoever has a shell) should append this handoff's Context digest as the Phase 1 dated entry.
- Real validator run pending a shell (see Failed approaches): run `python3 .opencode/skills/storyboard-planning/scripts/validate-storyboard.py projects/video-004/storyboard.json projects/video-004/script-en.json` from the repo root and expect `OK: 15 scenes, total 180.0s` + `OK: duration within 10% of 3 min target`.
