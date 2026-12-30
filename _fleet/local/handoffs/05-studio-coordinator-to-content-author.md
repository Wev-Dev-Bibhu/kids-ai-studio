# Handoff: studio-coordinator -> content-author

- **Task:** Re-author video-005's Hindi narration for **multi-character dialogue** (per-character `dialogue_turns[]`), keeping the same story, characters, rhyme/chorus, and scene timings.
- **Status:** ready

## Objective
Update `projects/video-005/script-hi.json` and `projects/video-005/storyboard.json` so every scene is spoken by its **lead character as first-person dialogue** via a per-scene `dialogue_turns[]` list (distinct locked voices: Tunnu `hm_psi`, Diya `hf_beta`) — **not** a single background narrator — so media-producer can synthesize true multi-character dialogue, emotion timelines, and 33 ms lip-sync and re-render the 15 shots with no further creative input.

## Output format
Edit in place (keep a `version`/note that this is the v3-dialogue pass) under `projects/video-005/`:
- `script-hi.json` — update per-scene text to the character-dialogue version; add `dialogue_turns` per scene (same shape as storyboard); keep `target_minutes` consistent.
- `storyboard.json` — per scene, ADD/UPDATE:
  - `character_id` — the scene's ONE lead (keep the existing rotation: `T T T T T D D T T D T T D T D`); this is the scene's **speaker**.
  - `voice_id` — the lead's locked Kokoro HI voice from `config/character_registry.json` (`tunnu` → `hm_psi`, `diya` → `hf_beta`).
  - `dialogue_turns` — `[ {"speaker": "<lead character_id>", "text": "<Hindi line(s) the lead speaks>"} ]`. **One speaker per scene = the lead character** (the Blender renderer draws one character per shot). Multiple turns by the same lead are allowed if useful; do NOT put a different speaker's turn in a scene (that character isn't on screen).
  - `narration.hi` — must be the scene's **spoken text = the joined `dialogue_turns` text** (this is what `hi.srt` subtitles and the validator use). Do not leave third-person narration describing the scene; rewrite as what the character says.
- Keep all other scene fields unchanged (duration_seconds, environment_id, action, animation, sfx, transition, motion_prompt, visual_description, rhyme_group, etc.).
- Re-run `python3 projects/video-005/validate_storyboard_hi.py` and report the exact command + output.

## Sources and tools
- **Prior handoff + production order (read first):** `projects/video-005/production-order.json`, `projects/video-005/storyboard.json`, `projects/video-005/script-hi.json`, `_fleet/local/handoffs/01-studio-coordinator-to-content-author.md`.
- **New dialogue standard:** `integrations/tts/dialogue_synth.py` (reads `[{speaker, text}]`, uses each character's locked voice from `config/character_registry.json`), `integrations/blender/emotion_timeline.py` (clause-level emotion cues from the text), `integrations/blender/lipsync_adapter.py` (33 ms visemes). Smoke example: `projects/blender-pilot/dialogue_smoke_turns.json`.
- **Voice map:** `config/character_registry.json` → `tunnu.voice_profile.hi = hm_psi`, `diya.voice_profile.hi = hf_beta`.
- **Skills:** `script-writing`, `hindi-adaptation`, `hindi-verification`, `storyboard-planning`.

## Boundaries
- **Hindi-only** (unchanged). No `script-en.json`; `narration.en` waived.
- **Keep the story, cast, scene count (15), durations (13 s each), lead rotation, environments, actions, SFX keys, transitions, chorus at scene-012 & scene-014, and background_song_note.** Only the spoken text becomes character dialogue.
- **One speaker per scene** (= the lead `character_id`). Multi-character voices come from alternating leads across scenes (Tunnu `hm_psi` / Diya `hf_beta`), NOT from multiple speakers in one shot.
- **Same pacing bound:** each scene's spoken text must still fit 13 s (~2.2–2.5 HI words/s, ~1.4–2.55 accepted) — keep it close to the current word counts. No Latin letters; use तुम register (not आप); correct gendered forms; clean Devanagari; **no spoken onomatopoeia** (no बोइंग/धम्म-धम्म/टप-टप etc.).
- Keep the rhyme/chorus rhythm; chorus lines identical at scene-012 and scene-014 (both leads are tunnu).
- Storyboard/script only — no audio/renders.

## Context digest
- Run `bibhuti-20261229T144500Z`; project `video-005`; v3-dialogue pass (content was v1-HI, media was v2-realism).
- User's new studio features: multi-character dialogue voices (per-character locked Kokoro voices, NOT a single narrator), narration-based emotion (`--emotions`), 33 ms lip-sync. They confirmed regenerating video-005 Hindi with these.
- The Blender renderer renders ONE character per shot and takes ONE `--visemes` + ONE `--emotions` timeline for that shot → each shot's dialogue must be the on-screen lead speaking.
- Prior narration was third-person single-narrator (`hf_alpha`); it must now become the character's own spoken lines.
- Tone: warm, joyful, ages 2–6; the "echo returns what you say" kindness message must stay clear.

## Failed approaches
- Do NOT put two different speakers in one scene's `dialogue_turns` — only one character is rendered per shot.
- Do NOT leave the old narrator-style description in `narration.hi`; `narration.hi` must equal the joined `dialogue_turns` text (subtitle source).
- Do NOT change durations, cast, scene count, actions or the chorus structure.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-005/storyboard.json` | to update (dialogue_turns + narration.hi) | draft |
| `projects/video-005/script-hi.json` | to update (dialogue_turns) | draft |
| `config/character_registry.json` | locked HI voice per character | reference |
| `projects/blender-pilot/dialogue_smoke_turns.json` | dialogue_turns example shape | reference |

## Acceptance criteria
- Every scene has `dialogue_turns` (list of `{speaker, text}`), with speaker == the scene's lead `character_id` only, and the correct `voice_id` (`tunnu`→`hm_psi`, `diya`→`hf_beta`).
- `narration.hi` == joined `dialogue_turns` text for every scene; text is first-person character dialogue (not third-person narrator), with तुम register, clean Devanagari, no spoken onomatopoeia, correct gender, rhyme/chorus intact.
- `validate_storyboard_hi.py` exit 0 (exact command + output reported); total duration still 195 s; 15 scenes; lead rotation unchanged; chorus identical at s012/s014.
- Write `_fleet/local/handoffs/06-content-author-to-media-producer.md` per template; ledger R8 → `done`.

## Open questions
- For scenes that previously used narrator scene-setting (e.g. establishing the hill/forest), let the on-screen lead say a natural first-person line that still carries the setup; keep the takeaway and goodbye clear.
