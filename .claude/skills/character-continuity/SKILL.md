---
name: character-continuity
description: |
  Methodology for maintaining a channel character bible and reusable reference assets so the same character renders consistently across scenes and videos. Use when establishing a new character, when a character drifts between scenes, when reusing backgrounds, or when checking styling for trademark/derivative risk.
x-fleetsmith-origin: human
---

Methodology skill for the **media-producer** agent (work type #5). It maintains
the long-lived character bible and reference assets that keep characters visually
consistent across scenes and across videos, with asset-reuse discipline and a
check against accidentally trademarked/derivative styling. Scope note: serves
media-producer; derivative-styling risk is re-checked by qa-reviewer.

**With this skill vs without:** a without-skill run regenerates a character from a
fresh prompt each scene and the character drifts; a with-skill run pins each character
to a stored reference image plus a fixed seed/recipe, so the same bunny renders the
same way in scene 1 and scene 40 — and to the same look in the next video.

## 1. The character bible is the source of truth

For each character keep a durable entry under `assets/characters/<name>/`:
`character.json` (name, age, species, personality, palette hexes, silhouette notes),
one or more **locked** reference images, and the generation recipe (`model`, `seed`,
`lora`, `negative_prompt`). New scenes reference these; they do not re-describe the
character from memory.

## 2. Pin generation for reproducibility

The recipe in `character.json` is what the renderer reproduces. Changing a reference
image without bumping the recipe silently breaks continuity — version both together,
and never overwrite a reference that shipped in a video.

## 3. Continuity across scenes and videos

Reuse the same reference image and seed; the storyboard's `characters[]` selects them
(visual-generation loads these). Keep backgrounds and palette stable so a child
recognises the world instantly — this is the channel's identity (plan §2).

## 4. Derivative / trademark screen

Before adopting a look, confirm it is *ours*: no recognisable trademarked character,
logo, or living-artist style; no near-copy of another channel's mascot. Record the
basis in `character.json` (`originality_note`). This is the producer's gate; QA
re-checks it.

## 5. Output

Updated `assets/characters/<name>/` (bible + locked refs + recipe) that
`visual-generation` consumes. Read `references/character-bible-schema.md` when adding
a character, versioning a reference, or writing the originality note.
