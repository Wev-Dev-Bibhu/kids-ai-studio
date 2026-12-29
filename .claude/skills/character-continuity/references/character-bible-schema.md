# Character bible schema

`assets/characters/<name>/character.json`:

```json
{
  "name": "bunny",
  "species": "rabbit",
  "age": "child",
  "personality": "curious, kind",
  "palette": ["#F6D6C2", "#8B5E3C", "#FFFFFF"],
  "silhouette_notes": "long ears, round body, no other rabbit",
  "recipe": {
    "model": "<checkpoint name>",
    "seed": 123456,
    "lora": "<optional>",
    "negative_prompt": "scary, teeth, text, watermark, extra fingers"
  },
  "references": ["ref-001.png", "ref-002.png"],
  "version": 2,
  "originality_note": "original design; not modelled on any existing character"
}
```

## Versioning rule

Bump `version` whenever the recipe or palette changes, and keep the old reference
files (never delete a shipped reference). Scenes record the version they used.

## Originality note

One sentence stating the basis for originality. Absence of this field blocks the
character from the asset manifest.
