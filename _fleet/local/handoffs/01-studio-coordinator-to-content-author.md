# Handoff: studio-coordinator -> content-author

- **Task:** Author video-004 — the second WonderTales World episode, a **live-cartoon** story — as a bilingual (EN master + HI transcreation) script and build-ready live-I2V storyboard.
- **Status:** ready

## Objective
Produce, for run `bibhuti-20261225T145020Z`, a ranked `topic.json`, a complete English master `script-en.json`, a natural Hindi transcreation `script-hi.json`, and a build-ready `storyboard.json` whose every scene carries the live-animation contract in `projects/video-004/production-order.json` — so media-producer can generate a ComfyUI keyframe + LTX-Video image-to-video clip per scene and render a live bilingual cartoon with no further creative input needed.

## Output format
Write to `projects/video-004/`:
- `topic.json` — ranked candidates with the §8 shape used by video-002/video-003 (`topic` with id/pillar/title/hook/learning_goal/scores/weighted_total/closest_treatment/differentiator/recommended; `candidates[]`, `weighting`).
- `script-en.json` — English master script: `run_id`, `project`, `pillar`, `template`, `target_minutes` (must match the storyboard duration within ±10%), scene/segment text, rhyme/moral structure, and `characters[]`.
- `script-hi.json` — Hindi transcreation of the same scenes (natural children's register, rhyme/rhythm, correct gendered forms, clean Devanagari; NOT word-for-word translation). Same scene ids/segments as the English.
- `storyboard.json` — plan §8 contract PLUS the live-animation contract. Per scene REQUIRED: `scene_id`, `duration_seconds`, `characters[]`, `visual_description` (full still-frame description for the SDXL keyframe), `narration.en` (non-empty), `narration.hi` (non-empty and a transcreation of the English), `transition` ∈ {cut, fade, xfade}; AND from production-order `scene_animation_contract.required_fields`: `camera{motion,strength,focus}`, `character_motion[]`, `fx[]`, `motion_prompt` (I2V-safe: one continuous shot, intended motion only, no cuts/morph/flicker/identity drift).
- Also include per-scene an `environment` field (setting name, e.g. "Wonder Meadow — golden morning") used by the keyframe generator.

Validate before finishing: `python3 .opencode/skills/storyboard-planning/scripts/validate-storyboard.py projects/video-004/storyboard.json projects/video-004/script-en.json` and confirm it passes for the EN master. Report the exact command + output.

## Sources and tools
- **Production order (read first):** `projects/video-004/production-order.json` — carries languages (en+hi), format, duration (target 180 s, band 180–300 s), palette, cast policy, the full `scene_animation_contract` and `animation_direction` (live I2V), and the background-rhyming-song requirement. Also read its `scene_count_guidance` (12–16 scenes, ~10–14 s each; do not exceed 20 scenes).
- **Creative brief:** `~/Downloads/wondertales_world_ai_agent_brief.md` — universe identity, colour palette, character roster (Leo, Mia, Bobo, Tiko, Ellie, Zuzu), environments (Wonder Meadow, Happy Village, Magic Forest, Learning School, Candy Land, Dreamland), storyboard fields, narrative structure (introduce → small challenge → explore → resolve through kindness/curiosity/teamwork → positive takeaway).
- **Skills (load them):** `topic-research`, `script-writing`, `hindi-adaptation`, `storyboard-planning`.
- **Prior-run shape (read for contract shape only, NOT content):** `_fleet_prev/video-003-run/` and `projects/video-003/{topic,script-en,storyboard}.json` (note video-003 was HI-only with the en rule waived — THIS run is bilingual so `narration.en` is required again; check the validator's §8 rules).
- **Character anchors:** `assets/characters/cast.json` (prompts/seeds for zuzu, tiko, props). You may add a 3rd WonderTales character anchor there (or request it in your handoff) if the story needs it — cast ≤3.
- **Hindi register:** `.opencode/skills/hindi-adaptation/` and `.opencode/skills/hindi-verification/`.

## Boundaries
- **Bilingual EN + HI.** Both languages complete. Hindi is a transcreation, not a literal translation.
- **Cast ≤ 3** WonderTales characters (pick the smallest cast the story needs; consistent identity across scenes matters because every scene is AI-generated).
- **New story** — do NOT reuse video-003's premise ("Zuzu and the Twinkling Star": sleepy star that can't glow), the same cast pairing (Zuzu+Tiko) is allowed only if the story is genuinely different; prefer a fresh combination.
- **Original only:** no copyrighted characters/franchises/studios/logos/signature designs; original lyrics and story. State each topic's `closest_treatment` and a MATERIAL `differentiator` (concept/character/song/visual — not "3D style").
- **Ages 2–6.**
- **Duration & narration pacing:** each scene's narration must fit its `duration_seconds` at a natural kids pace (~2.3–2.6 EN words/s; ~2.2–2.5 HI words/s) — do not write 50 words for a 10 s scene. Total duration within 180–300 s and within ±10% of `target_minutes`.
- **Motion prompts must be I2V-safe** and describe actions the characters can actually do in ~6 seconds of generated video (blink, wave, walk, hop, flap, nod, tail wag, dance, fly, look around) — no scene changes, no cuts, no text appearing.
- **Storyboard only** — do not generate images, audio, or video; that is media-producer's phase.
- **Background rhyming song is required** (gate condition): the story must afford a recurring rhyme/chorus a producer can set as a ducked instrumental bed. Name the rhyme group / chorus moments and clean scene boundaries for ducking in `background_song_note`.
- Stop when the four JSONs exist and validate; do not start media work.

## Context digest
- Run id `bibhuti-20261225T145020Z`; project `video-004`; second WonderTales World episode. Fresh run: video-003 archived in `_fleet_prev/video-003-run/`.
- User request this run: new story; they added a new local ComfyUI so generated cartoons "look real"; they want a **live cartoon story, not just images used in a video** — i.e. truly animated scenes via image-to-video.
- Local toolchain now: ComfyUI 0.50.0 running at 127.0.0.1:8188; SDXL `DreamShaperXL_Lightning-SFW`; LTX-Video 2B distilled + T5-XXL; `integrations/comfyui/animate_i2v.py` produces ~3–6 s live clips (~75 s per 49-frame clip). Piper TTS present for EN (`en_US-lessac-medium`) and HI (`hi_IN-pratham-medium`). ffmpeg 9.0.2 (xfade/zoompan, no libass).
- Per-scene video is generated from a keyframe + a motion prompt; so write `visual_description` as a rich still (what the frame shows) and `motion_prompt` as the action (what moves). They must agree.
- Prior videos: video-001 (rhymes, EN+HI), video-002 (educational, HI-only, published), video-003 (moral story, HI-only, private). Vary pillar/theme from all three; recommend a discovery/adventure-leaning pillar.
- Channel rule: no public/scheduled publish without a human approval record — this run stops at the approval package.

## Failed approaches
- video-003's `narration.en` waiver does NOT apply this run — both languages are required; do not omit English.
- Do not design scenes requiring complex multi-action continuity across a cut inside one clip — LTX clips are ~3–6 s single shots with gentle motion.
- Do not exceed ~20 scenes or write narration longer than the scene's duration.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-004/production-order.json` | run contract + live-animation contract | final |
| `~/Downloads/wondertales_world_ai_agent_brief.md` | creative brief (external) | final |
| `_fleet_prev/video-003-run/` | prior run-state (contract shape only) | reference |
| `assets/characters/cast.json` | character anchors (zuzu, tiko, props) | reference |

## Acceptance criteria
- `projects/video-004/topic.json`, `script-en.json`, `script-hi.json`, `storyboard.json` exist and parse as JSON.
- Storyboard validates against the storyboard validator using the EN master (exact command + output reported).
- Total duration within 180–300 s and within ±10% of `script-en.json.target_minutes`; scene count 12–16 (≤20).
- Every scene has `duration_seconds`, `characters[]`, `environment`, `visual_description`, `narration.en`, `narration.hi`, `transition`, AND the full animation contract (`camera`, `character_motion`, `fx`, `motion_prompt`).
- Hindi reads as natural children's register (transcreation, not literal); rhyme/rhythm intact; correct gendered forms; clean Devanagari.
- Cast ≤3 WonderTales characters; story follows the introduce→challenge→explore→resolve→takeaway structure; original, not a repeat of video-003.
- `background_song_note` names the recurring rhyme/chorus and ducking boundaries.
- `_fleet/local/handoffs/02-content-author-to-media-producer.md` written per template with all required sections; ledger row R1 updated.

## Open questions
- Pillar/template choice and cast are yours to recommend; if two candidates tie, pick the one whose live-motion potential best showcases LTX-Video I2V.
