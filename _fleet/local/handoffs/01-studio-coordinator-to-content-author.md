# Handoff: studio-coordinator -> content-author

- **Task:** Author video-005 — a **new, interesting WonderTales World story**, **Hindi-only**, built for the studio's **realistic Blender 3D** pipeline — as a Hindi master script and a build-ready 3D-scene-contract storyboard.
- **Status:** ready

## Objective
Produce, for run `bibhuti-20261229T110114Z`, a ranked `topic.json`, a complete Hindi master `script-hi.json`, and a build-ready `storyboard.json` whose every scene carries the 3D scene contract in `projects/video-005/production-order.json` — so media-producer can build new 3D characters, render one Blender shot per scene with Hindi lip-sync, and assemble a realistic 3D Hindi video with no further creative input needed.

## Output format
Write to `projects/video-005/`:
- `topic.json` — ranked original story candidates (same §8 shape used by video-002/003/004: `topic` with id/pillar/title/hook/learning_goal/scores/weighted_total/closest_treatment/differentiator/recommended; `candidates[]`; `weighting`).
- `script-hi.json` — **Hindi master script** (this run is Hindi-only; there is NO `script-en.json`): `run_id`, `project`, `pillar`, `template`, `target_minutes` (must match the storyboard duration within ±10%), per-scene narration + rhyme/moral structure, `characters[]` with the NEW characters (id, name_hi, species_preset, colors, voice_profile for Kokoro HI), and `background_song_note`.
- `storyboard.json` — plan §8 storyboard shape (storyboard-level: `run_id`, `project`, `title`, `lang`, `pillar`, `template`, `target_duration_seconds`, `character_cast`, `background_song_note`, `scenes[]`) PLUS the 3D scene contract. Per scene REQUIRED: `scene_id`, `duration_seconds`, `character_id` (ONE lead), `characters[]` (keep to the lead), `environment_id` ∈ {meadow, magic_forest, pond, sunny_hill}, `environment` (label), `visual_description`, `narration.hi` (non-empty; `narration.en` waived this run), `action{type,emotion,camera}` (enums in production order), `animation{body_action,facial_expression,lip_sync:true}`, `sfx[]`, `transition` ∈ {cut,fade,xfade}, `motion_prompt`.
- Validate before finishing: confirm all scenes parse, every scene carries `narration.hi` + the full 3D scene contract, and per-scene Hindi word count fits `duration_seconds` at a natural kids pace (~2.2–2.5 HI words/s). Report the exact validation command + output. (The bundled `validate-storyboard.py` requires `narration.en` too; for this Hindi-only run the en-requirement is waived — state explicitly that you validated the HI-only shape.)

## Sources and tools
- **Production order (READ FIRST — the contract):** `projects/video-005/production-order.json` — carries the Hindi-only override, format (1280x720, 24 fps, 3D EEVEE), target 180 s / band 180–300 s, scene count guidance 12–16 (≤20), the full `scene_contract.required_fields`, `animation_direction` (Blender 3D engine, supported value enums), `voice_direction` (Kokoro HI hf_alpha/hf_beta), `sfx_direction` (no spoken onomatopoeia), `subtitle_direction` (no burned subtitles), and the background-rhyming-song requirement.
- **3D engine references (to match the enums exactly):** `core/workflow/scene_contract.schema.json`, `config/character_registry.json` (species presets + voice profiles), `integrations/blender/scene_renderer.py` (what actions/environments/cameras actually exist), `projects/pilot-3d-001/SC001.json` + `run_pilot.py` (a real scene spec + proven runner).
- **Creative brief:** `~/Downloads/wondertales_world_ai_agent_brief.md` — universe, palette, narrative structure (introduce → small challenge → explore → resolve through kindness/curiosity/teamwork → positive takeaway).
- **Skills (load them):** `topic-research`, `script-writing`, `storyboard-planning`, `hindi-adaptation`, `hindi-verification`.
- **Prior-run shape (contract shape ONLY, not content):** `_fleet_prev/video-004-run/` and `projects/video-004/{topic,script-en,script-hi,storyboard}.json`; video-003 was also HI-only (`projects/video-003/storyboard.json`) — see how its scenes carry `narration.hi` only.
- **Hindi register:** `.opencode/skills/hindi-adaptation/` and `.opencode/skills/hindi-verification/`.

## Boundaries
- **Hindi-only.** `script-hi.json` is the master. Every storyboard scene carries `narration.hi`; do NOT spend work on an English master this run.
- **NEW characters per story (hard):** build 1–2 brand-new original characters from the supported species presets in `config/character_registry.json` (dragon, puppy, elephant, duck, tiger, bunny, bear). Do NOT reuse zuzu, ducky (pilot), bobo, or ellie. Give them new ids, Hindi names (Devanagari), colors, and a Kokoro HI voice_profile (hf_alpha / hf_beta / hm_omega / hm_psi). Cast ≤3, but the Blender renderer renders ONE lead character per shot — design scenes so each shot is carried by one character (alternate characters scene-by-scene if you use two).
- **New story** — do NOT repeat video-003 ("Zuzu and the Twinkling Star"), video-004, or the pilot's pond/butterfly beat. Original only; no copyrighted characters/franchises/studios/logos/signature designs. State each topic's `closest_treatment` and a MATERIAL `differentiator`.
- **Ages 2–6.** Simple, warm, joyful language; one clear takeaway.
- **Duration & pacing:** total within 180–300 s and within ±10% of `script-hi.json.target_minutes`; 12–16 scenes at ~10–14 s each. Each scene's Hindi narration must fit its `duration_seconds` (~2.2–2.5 HI words/s) — do not write 50 words for a 10 s scene. Aim total ≥181 s (land inside the 180 s band floor; e.g. 15 × 12.5 s minus xfades).
- **Scene contract must use ONLY supported enum values** from the production order (`environment_id`, `action.type`, `action.emotion`, `action.camera`). Each scene must be a single continuous Blender shot (one character, one environment, one action type).
- **No spoken onomatopoeia in narration** (no "बोइंग!", "धम्म-धम्म!", "टप-टप!", "छप-छप!" etc.); name desired cartoon SFX in `sfx[]` using `cartoon_sfx` LIB keys (see `integrations/tts/cartoon_sfx.py` — hop, splash, sparkle, wheee, etc.).
- **Storyboard only** — no images/audio/video generation (that's media-producer's phase).
- **Background rhyming song is required** (gate condition): give the story a recurring Hindi rhyme/chorus a producer can set as a ducked bed; name the rhyme group / chorus scenes and clean ducking boundaries in `background_song_note`.
- **Handoff:** write `_fleet/local/handoffs/02-content-author-to-media-producer.md` per `HANDOFF.template.md`, and update ledger row R1 to `done` with artifact paths.

## Context digest
- Run id `bibhuti-20261229T110114Z`; project `video-005`; fresh run (video-004 archived in `_fleet_prev/video-004-run/`).
- User request this run: "start a new interesting story and create a hindi only video"; and "I did some changes to make videos realistic" — the studio added a **story-driven Blender 3D engine** (CHANGELOG 2026-12-29): new characters per story, Blender 5.3.1 EEVEE 'Pixar-Junior' look, rigged actions, lip-sync, warm lighting. Proven by `projects/pilot-3d-001`.
- Hindi-only is an explicit user override of the EN+HI default: master = `script-hi.json`; `narration.en` waived. Recorded in the production order.
- Local TTS is **Kokoro-82M** (HI voices hf_alpha/hf_beta/hm_omega/hm_psi, lang="hi"); Piper is deprecated. Hindi lipsync uses the acoustic fallback in `lipsync_adapter.py` (Rhubarb is EN-only).
- The realistic look comes from the Blender engine — so the storyboard's value is the 3D scene contract (environment_id, action.type/emotion/camera, per-scene duration, narration.hi) plus a clear story.
- Prior videos: video-001 (rhymes), video-002 (educational, HI-only), video-003 (moral story, HI-only), video-004 (discovery, EN+HI). Vary pillar/theme from all four; recommend a fresh adventure/kindness-leaning pillar.
- Channel rule: no public/scheduled publish without a human approval record — this run stops at the approval package.

## Failed approaches
- Do not assume the old ComfyUI/LTX-Video storyboard contract (`camera.motion` pan/zoom, `character_motion[]` with idle_bob/walk list, `fx[]`) — THIS run uses the Blender 3D scene contract (one `character_id`, `environment_id`, `action{type,emotion,camera}`, `animation{body_action,facial_expression,lip_sync}`).
- Do not write `narration.en` (not required this run) or a `script-en.json`.
- Do not reuse Zuzu/Bobo/Ellie/Ducky — new characters are required.
- Do not exceed ~20 scenes or write narration longer than the scene duration.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-005/production-order.json` | run contract + 3D scene contract + direction | final |
| `core/workflow/scene_contract.schema.json` | 3D scene spec schema (enums) | reference |
| `config/character_registry.json` | species presets + voice profiles | reference |
| `projects/pilot-3d-001/run_pilot.py` | proven 3D pilot runner | reference |
| `assets/characters/cast.json` | prior character anchors (do NOT reuse) | reference |
| `~/Downloads/wondertales_world_ai_agent_brief.md` | creative brief | reference |

## Acceptance criteria
- `projects/video-005/topic.json`, `script-hi.json`, `storyboard.json` exist and parse as JSON.
- Storyboard validated for the HI-only shape (every scene has non-empty `narration.hi`); exact command + output reported.
- Total duration within 180–300 s (aim ≥181 s) and within ±10% of `script-hi.json.target_minutes`; scene count 12–16 (≤20).
- Every scene has `duration_seconds`, ONE `character_id`, `environment_id` (enum), `environment`, `visual_description`, `narration.hi`, `action{type,emotion,camera}` (enums), `animation{body_action,facial_expression,lip_sync:true}`, `sfx[]`, `transition`, `motion_prompt`.
- NEW story characters defined (new ids, Hindi names, species_preset, colors, Kokoro HI voice_profile) — not zuzu/bobo/ellie/ducky.
- Hindi reads as natural children's register (transcreation-quality, not literal), clean Devanagari; rhyme/rhythm intact; correct gendered forms; no spoken onomatopoeia.
- Story follows introduce→challenge→explore→resolve→takeaway; original, not a repeat of prior episodes; cast features 1–2 characters (≤3).
- `background_song_note` names the recurring Hindi rhyme/chorus and ducking boundaries.
- `_fleet/local/handoffs/02-content-author-to-media-producer.md` written per template with all sections; ledger row R1 updated.

## Open questions
- Pillar/template, story premise, and cast are yours to recommend; pick the premise whose single-character-per-shot 3D actions (JUMP, WAVE, DANCE_LOOP, WALK_LOOP, TALK_IDLE, etc.) and 4 environments best showcase the realistic 3D look.
