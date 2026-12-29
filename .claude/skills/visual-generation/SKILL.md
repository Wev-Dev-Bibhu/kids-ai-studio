---
name: visual-generation
description: |
  Methodology for generating child-appropriate scene images from a storyboard using ComfyUI — prompt construction, seed/reference control for character consistency, and safe imagery — producing the image assets. Use when a scene needs imagery, when a character must match its reference, or when an image is off-model or inappropriate for ages 2-6.
x-fleetsmith-origin: human
---

Methodology skill for the **media-producer** agent (work type #6). It drives the
local image model (ComfyUI) to produce per-scene images from `storyboard.json`
plus character references, with prompt/seed/reference control and child-appropriate
imagery. Scope note: serves media-producer; visual consistency and safety are
re-checked by qa-reviewer.

**With this skill vs without:** a without-skill run writes one prompt per scene and
gets inconsistent, sometimes off-model or unsettling images; a with-skill run builds
each prompt from the storyboard's `visual_description` *plus* the pinned character
recipe, so scenes are on-model, on-palette, and safe for ages 2–6 — and it writes
exactly one image per scene that `video-assembly` expects by name.

## 1. Inputs

`storyboard.json` (per-scene `visual_description`, `characters[]`) and the character
bible under `assets/characters/` (`character-continuity`). Work scene by scene; do
not batch across videos that use different characters.

## 2. Prompt construction

Compose each prompt as `[subject from visual_description] + [character reference
token/name] + [style/palette from the bible] + [composition/camera]`. Append the
bible's `negative_prompt` — that is where "photorealistic child", text artefacts, and
scary elements get excluded. Prefer the project's ComfyUI workflow template over
ad-hoc node graphs so runs are reproducible.

## 3. Reference and seed control

Load the character's locked reference image (IPAdapter/ControlNet or the template's
equivalent) and the stored seed so the character matches its bible. Vary only what the
scene needs (pose, background) — hold identity fixed.

## 4. Child-appropriate imagery

Reject anything frightening, violent, or suggestive; nothing a 2–6 year old could
imitate harmfully. Faces friendly, colours warm, no clutter. Regenerate rather than
ship an image you had to talk yourself into.

## 5. Output

One image per scene at the template's resolution: `images/scene-XXX.png` (matching
`scene_id`). Report the generation recipe used. Read
`references/comfyui-prompts.md` when building a prompt, when a character is off-model,
or when tuning the safety negative prompt.
