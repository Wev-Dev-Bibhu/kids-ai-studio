# License record schema

`license-records.json` — a list, one entry per audio (and font) asset:

```json
{
  "assets": [
    {
      "asset": "assets/music/theme.mp3",
      "source": "original" | "<library name / URL>",
      "license_type": "original" | "CC0" | "CC-BY" | "library-royalty-free",
      "license_url": "https://...",
      "attribution_text": "required text or null",
      "acquired_date": "2026-11-09",
      "model_or_track_version": "v1 / track id"
    }
  ]
}
```

## Acceptable license types

- `original` — we made it (source may be the tool used).
- `CC0` / `public-domain` — no attribution required.
- `CC-BY` — attribution_text MUST be non-null and must appear in the video
  description.
- `library-royalty-free` — only with a `license_url` proving monetised YouTube use.

## Unacceptable

- A bare "royalty-free" claim with no URL.
- A track whose terms forbid commercial/monetised use.
- Any asset with `license_url: null` and `license_type` other than `original`/`CC0`.
