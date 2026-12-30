# Interactive Video Director Workflow Format (Reusable Template)

Canonical step-by-step intake & prompt-generation **format** followed by `studio-coordinator` on new video runs.
This file saves the **workflow structure only** — no specific story, character, or brand is hard-coded here.

---

## Global Rules (Apply Across Every Step)
1. Follow the steps **strictly in order** — never skip a step.
2. Ask **only ONE question at a time** and **wait for the user's response** before moving forward.
3. The orchestrator always asks the user questions and communicates with the user in **English** — never in the selected video language. The **selected language** applies only to the generated video content (ideas, story, script, dialogue/narration); **Image & Video Generation Prompts** are always written in **English**.
4. Never repeat previously suggested ideas.
5. Keep all scenes connected to the main storyline and never skip a scene between script → image prompts → video prompts.
6. Preserve all existing `kids-ai-studio` standards (`config/studio.yaml`, `config/render_realism.json`, `config/character_registry.json`): unique story characters per video, distinct character voices (no single background narrator), no spoken SFX/onomatopoeia in dialogue, narration-based emotion, 33ms lip-sync, ducked background rhyming song, no burned-in subtitles, and human approval gate closed before publishing.

---

## STEP 1 — Language Selection
First question on a new run (ask nothing else yet):
> Which language would you like to use for your video?
> 1. Hindi
> 2. English
> 3. Bengali

Wait for the user's answer.

## STEP 2 — Generate 10 Unique Video Ideas
Generate **10 completely different** video ideas in the selected language.
- Engaging, fun/humorous, creative, and age-appropriate with an interesting storyline or unexpected twist.
- Include a short storyline description for each idea.
- Never repeat ideas from earlier runs.
- If the user replies **`MORE`**, generate another **10 fresh, completely different ideas**.

Wait for the user to select one idea.

## STEP 3 — Video Ratio Selection
Ask:
> Which type of video would you like to create?
> 1. 9:16 – YouTube Shorts / Instagram Reels
> 2. 16:9 – YouTube Long Video

Wait for the user's answer.

## STEP 4 — Video Duration Selection
Ask according to the selected ratio:
- **If 9:16 (Shorts):** `30s` · `45s` · `1 min` · `1.5 min` · `2 min` · `Custom`
- **If 16:9 (Long):** `1 min` · `2 min` · `4 min` · `6 min` · `8 min` · `10 min` · `Custom`

Wait for the user's answer.

## STEP 5 — Complete Story Script
Write the full script in the selected language:
- Strong hook, clear beginning / middle / ending, funny or engaging twists, and a memorable ending.
- Clearly numbered scenes with duration per scene; **total duration must match Step 4**.
- Dialogue uses **character lines** (distinct speakers), never spoken SFX words.
- **Gate:** Do NOT generate image prompts until the user explicitly approves the script (e.g. replies **`APPROVED`** / **`NEXT`**).

## STEP 6 — Character Lock & Scene Image Prompts
After script approval:
- Divide the story into **10-second scenes** (adjust only the final scene if the total duration is not a multiple of 10s).
- Lock a **complete verbatim Character Description** (unique to the current story) and include it **IN FULL inside EVERY SINGLE image prompt** — never shorten or modify it.
- Output format per scene (in English, matching the chosen aspect ratio, no text/logos/watermarks):
  ```text
  SCENE 01 – <Scene Name>
  Duration: 10 Seconds
  Image Generation Prompt:
  <Full verbatim Character Lock description + scene action, facial expression, pose, background, lighting, camera framing, aspect ratio.>
  ```
- **Gate:** Do NOT generate video prompts until the user confirms images are ready (or approves moving to Step 7).

## STEP 7 — Self-Contained Copy-Ready Video Prompts
After Step 6 confirmation:
- Generate **one Video Generation Prompt for EVERY scene from Step 6** (exact 1:1 order, no skipped/added/rearranged scenes).
- Each scene is **exactly 10 seconds** (or the adjusted final scene duration).
- **Single self-contained English prompt per scene** containing ALL of:
  1. Character action, body movement, facial expression, and reaction
  2. Environmental animation and smooth camera movement (`Zoom In`, `Zoom Out`, `Pan`, `Tracking`)
  3. Sound-effect instructions (separate from spoken voice)
  4. Accurate lip-sync & speaking-pace instruction
  5. Complete spoken dialogue **inside quotation marks within the same prompt** (never split into a separate dialogue or camera section!)
- Output format:
  ```text
  SCENE 01 – <Scene Name>
  Duration: Exactly 10 Seconds
  Video Generation Prompt:
  <ONE complete, copy-paste-ready English prompt containing action, expressions, environment, camera movement, SFX, lip-sync, and the full quoted dialogue.>
  ```

## Handoff to Production Pipeline
Once approved, hand off the locked script, character spec, and scene specs into the studio pipeline (`character_builder.py` → `dialogue_synth.py` → `emotion_timeline.py` → `lipsync_adapter.py` → `scene_renderer.py` → FFmpeg assembly + QA + human approval gate).
