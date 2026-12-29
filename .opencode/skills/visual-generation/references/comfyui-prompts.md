# ComfyUI prompt patterns for kids' content

## Prompt skeleton

`"<subject>, <character name/reference token>, <art style>, <palette>, <camera>,
clean background, friendly, high detail, children's book illustration"`
negative: `"scary, photorealistic child, deformed, extra limbs, text, watermark,
cluttered, dark, violent"`

## Reference control

- Keep one workflow template per channel; export it as JSON and version it.
- Feed the locked reference image through IPAdapter (style/character) and/or
  ControlNet (pose/lineart). Do not free-hand the identity from text.
- Reuse the bible `seed` for identity consistency; vary the seed only when a scene
  legitimately needs a new composition, then fold the winner back into the bible.

## Off-model triage

1. Character wrong → reference image not loaded, or reference token absent.
2. Palette wrong → palette not in prompt, or style LoRA overriding it.
3. Composition wrong → camera phrase missing; add it.
4. Unsafe element → strengthen the negative prompt and re-run; never hand-edit into
   acceptance.

## Batch note

Generate all scenes for a video in one pass with the same template so colour and
lighting are uniform; a mid-video model swap is a continuity FAIL.
