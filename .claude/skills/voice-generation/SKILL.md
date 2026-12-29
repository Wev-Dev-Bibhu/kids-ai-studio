---
name: voice-generation
description: |
  Methodology for generating English and Hindi narration with a local TTS (Piper et al.) — voice selection, per-scene generation, EN/HI parity, and Hindi pronunciation sanity — producing the audio assets. Use when a storyboard needs narration, when Hindi pronunciation is off, or when one language track is missing.
x-fleetsmith-origin: human
---

Methodology skill for the **media-producer** agent (work type #7). It generates
EN and HI narration per scene with a local TTS, keeping the two language tracks in
parity and catching obvious pronunciation artifacts. Scope note: serves
media-producer; narration-vs-script divergence is re-checked by qa-reviewer via
ASR (brief §5 risk #3).

**With this skill vs without:** a without-skill run synthesises one language (or
mismatched voices) and leaves silent scenes; a with-skill run emits one audio file per
scene **for each language**, with a consistent voice and normalised format, so EN and
HI are guaranteed complete and `video-assembly` can mux both — and it flags
pronunciation artefacts before the render.

## 1. Voice selection (local)

Use a local TTS. Piper is the reference implementation — current canonical repo
`github.com/OHF-Voice/piper1-gpl` (formerly `rhasspy/piper`): English voices such as
`en_US-lessac-medium` / `en_US-amy-medium`; Hindi **medium** voices `hi_IN-pratham-medium`
(male), `hi_IN-priyamvada-medium` (female), or `hi_IN-rohan-medium` (male). Pick one voice
per language per channel
identity and record it in the asset manifest — a voice that changes mid-video breaks
recognisability. Verify each model's commercial-use terms (plan §5) and record the
license with the voice asset.

## 2. Per-scene generation with parity

Generate one clip per scene per language from `narration.en` / `narration.hi` in
`storyboard.json`, keyed by `scene_id`. The output sets must be 1:1 —
`audio/en/scene-XXX.wav` and `audio/hi/scene-XXX.wav`. A scene present in one language
and missing in the other is a parity failure; regenerate, don't ship.

## 3. Normalise the format

Same sample rate, channel count, and loudness baseline for every clip (a consistent
baseline here is what lets `video-assembly` mix deterministically). Trim leading and
trailing silence so scene timing holds.

## 4. Pronunciation sanity (Hindi especially)

Hindi TTS mis-pronounces some proper nouns, conjuncts, and numbers. Listen-check (or
ASR-check) the Hindi track; where a word fails, respell it in the TTS input (or adjust
the script via content-author) rather than shipping a mangled word. This is the
producer-side catch that reduces the domain's HIGH narration risk (brief §5 risk #3).

## 5. Output

`audio/en/*.wav` and `audio/hi/*.wav`, one per scene, plus the voice + license record
for the manifest. Read `references/tts-voices.md` for the voice table, the respell
conventions for hard Hindi words, and the parity checklist.
