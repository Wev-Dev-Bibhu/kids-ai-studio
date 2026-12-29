---
name: storyboard-planning
description: |
  Methodology for splitting a script into timed scenes with duration, narration, characters, visual description, and transition — reusing characters and templates — producing storyboard.json to the plan §8 contract. Use when a script needs a storyboard, when scene durations drift from the 3-6 minute target, or when a producer needs a build-ready scene plan.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/validate-storyboard.py *)
x-fleetsmith-origin: human
---

Methodology skill for the **content-author** agent (work type #4). It converts the
script into `storyboard.json`: timed scenes each carrying duration, narration,
characters, visual description, and transition, following the plan §8 contract and
reusing approved characters/backgrounds/templates. This is the build contract the
producer consumes. Scope note: serves content-author; scene timing is re-verified
by qa-reviewer.

**With this skill vs without:** a without-skill run writes a shot list with no
timing; a with-skill run emits a machine-validated storyboard whose scene durations
sum to the target, whose every scene names its characters and transition, and whose
EN and HI narration ride on the same scenes — so `video-assembly` can fan in without
asking questions.

## 1. One storyboard, both languages

Every scene carries `narration.en` **and** `narration.hi` (from the two scripts,
matched by segment id). This is what makes EN and HI versions share visuals (plan
§1). Never fork into separate storyboards per language.

## 2. Scene contract (plan §8)

Each scene: `scene_id`, `duration_seconds`, `characters[]`, `visual_description`,
`narration{en,hi}`, `transition`, and an `assets{}` block the producer fills in
(`image`, `audio_en`, `audio_hi`). Keep scenes 4–15 s; a static image held longer
than ~15 s loses a toddler's attention.

## 3. Timing must sum to target

Sum `duration_seconds` over all scenes and match the script's `target_minutes`
(3–6 min), leaving 1–2 s of outro. Drift is the most common handoff failure, so run
the bundled checker before handing off — do not eyeball it:

`python3 scripts/validate-storyboard.py storyboard.json script-en.json`

## 4. Reuse before invent

Assign characters and backgrounds from the existing character bible
(`character-continuity`) and templates (plan §7 `templates/*`) wherever the scene
allows. New assets are a cost and a continuity risk; strain to reuse.

## 5. Output — `storyboard.json`

A top-level `{ "scenes": [...] }` with the fields above. Read
`references/scene-contract.md` for the full field schema, the allowed transition
vocabulary, and a worked duration-sum example.
