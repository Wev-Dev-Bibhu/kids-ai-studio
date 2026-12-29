# Storyboard scene contract (plan §8)

```json
{
  "scenes": [
    {
      "scene_id": "scene-001",
      "duration_seconds": 12,
      "characters": ["bunny"],
      "visual_description": "A friendly bunny greets the viewer in a sunny garden",
      "narration": {
        "en": "Hello, friends! Shall we learn about colors?",
        "hi": "नमस्ते दोस्तों! चलो रंगों के बारे में सीखें।"
      },
      "transition": "cut",
      "assets": {
        "image": "images/scene-001.png",
        "audio_en": "audio/en/scene-001.wav",
        "audio_hi": "audio/hi/scene-001.wav"
      }
    }
  ]
}
```

## Required per scene

`scene_id` (unique, sortable), `duration_seconds` (>0), `characters[]` (non-empty,
from the bible), `visual_description`, `narration.en` + `narration.hi` (both
non-empty), `transition`.

## Transition vocabulary

`cut` (default, fastest), `fade`, `xfade`. Use only these so the render script's
filter graph can be built deterministically.

## Duration-sum example

Scenes of 10+12+8+10+12+6 = 58 s = 0:58… that is a Short. For a 4-minute main
video, target ~240 s across ~20–30 scenes. The checker warns when the sum is
outside ±10% of `target_minutes * 60`.
