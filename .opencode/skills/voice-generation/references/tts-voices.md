# Local TTS voices (Piper) & parity checklist

## Voice table (Piper, medium quality)

| Language | Voice id | Notes |
|----------|----------|-------|
| English (US) | en_US-lessac-medium | clear, neutral |
| English (US) | en_US-amy-medium | warm |
| English (US) | en_US-ryan-medium | male |
| Hindi | hi_IN-pratham-medium | male |
| Hindi | hi_IN-priyamvada-medium | female |
| Hindi | hi_IN-rohan-medium | male |

Engine: Piper — current canonical repo `github.com/OHF-Voice/piper1-gpl` (formerly
`rhasspy/piper`). Voice models live at huggingface.co/rhasspy/piper-voices (v1.0.0).
Record the exact version downloaded.

## Respell conventions (Hindi)

- Split long conjuncts into spoken syllables when the model mangles them.
- Write numbers as Hindi words, not digits: "२" → "दो".
- Add a comma for a natural pause; a full stop for a longer one.
- Loanwords: choose the spelling closest to the spoken sound the model has seen.

## Parity checklist

- [ ] count(audio/en) == count(audio/hi) == count(scenes)
- [ ] every filename matches its scene_id
- [ ] same sample rate + channels across all clips
- [ ] no clip is silent (duration > 0 and non-zero RMS)
- [ ] each clip's duration ≈ scene duration_seconds (± 0.5 s)
