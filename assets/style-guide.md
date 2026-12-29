# Studio Visual Style Guide — Style #5 (Stylized 3D + 2D Cartoon FX Hybrid)

Approved style reference: `assets/characters/zuzu/style-ref-001.jpg`  
Audience: Ages 2–6 (English + Hindi)  
Execution constraint: **Local-only** (Apple M5, 16 GB unified memory)

## Visual Direction

- **3D Base Layer:** Soft, realistically lit 3D animated characters and rounded environments. Velvety tactile materials, warm golden-hour rim light, soft global illumination, gentle shallow depth of field. Appealing, rounded, kid-safe proportions (zero uncanny valley).
- **2D Cartoon FX Layer:** Crisp, flat hand-drawn 2D cartoon effects layered on top — twinkling sparkles, bouncy white motion puffs, tiny glowing doodle swirls near wings/hands, and rosy hand-drawn cheek blush marks.
- **YouTube GenAI Label:** Clearly stylized animation → `containsSyntheticMedia: false`.

## Prompt Template (for local ComfyUI / SDXL / Flux-Schnell)

**Positive prompt:**
```text
stylized 3D animated feature film still, <CHARACTER_DESC>, <ACTION>, <SETTING>,
soft global illumination, warm golden-hour rim light, velvety tactile textures,
gentle shallow depth of field, rounded cute proportions, kid-safe ages 2-6,
layered with playful flat hand-drawn 2D cartoon effects, crisp twinkling sparkles,
bouncy white motion puffs, glowing doodle swirls, rosy cheek blush marks,
16:9 widescreen, no text, no watermark, no logos
```

**Negative prompt:**
```text
photorealistic, uncanny valley, scary, dark, gritty, horror, deformed limbs,
extra fingers, blurry, low quality, text, watermark, logo, signature,
flat 2D vector only, harsh shadows
```

## Recommended Local-Only Pipeline (Apple M5 / 16 GB RAM)

| Layer | Local Tool | Role |
|-------|------------|------|
| Base 3D scenes & characters | **ComfyUI** (SDXL + 3D/Pixar-style LoRA or quantized Flux) | Replaces Pillow geometric shapes with rich, textured 3D-lit frames |
| Subject cutout & depth | **rembg** / **Depth Anything** (local) | Generates real RGBA character + background depth layers for 2.5D parallax |
| 2D Cartoon FX | **Python / Pillow / FFmpeg** (`fx/` & `overlays/`) | Crisp animated 30fps sparkles, motion puffs, wing swirls, cheek blush |
| Motion (optional upgrade) | **AnimateDiff** or **LTX-Video** (short hero beats) / **Blender** (rigged 3D) | True limb/blink/wave motion beyond camera parallax |
| Final assembly | **FFmpeg** (existing `render_video.py`) | Parallax compositing, transitions, ducked music bed, subtitles, loudness |
