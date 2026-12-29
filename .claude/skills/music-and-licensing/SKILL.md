---
name: music-and-licensing
description: |
  Methodology for producing the required background rhyming song locally and deterministically, selecting music/SFX under a license constraint, mixing the song as a ducked bed under the narration, and recording the license for every asset used. Use when a video needs its required background rhyming song, when a storyboard scene needs music/effects, when a "royalty-free" claim has no license evidence, or when auditing the license records of a render.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/check-licenses.py *), Bash(${CLAUDE_SKILL_DIR}/scripts/check-rhyming-song.py *), Bash(${CLAUDE_SKILL_DIR}/scripts/make-rhyming-song.py *)
x-fleetsmith-origin: human
---

Methodology skill for the **media-producer** agent (work type #8). It produces the
**required background rhyming song** every video carries under its narration, selects
or creates other music/SFX appropriate to each scene's mood, and records a
usage/license record for every asset, so the target of zero policy issues is
auditable. Scope note: serves media-producer; license evidence is verified
independently by qa-reviewer (brief §5 risk #6).

**With this skill vs without:** a without-skill run drops in music labelled
"royalty-free" with no evidence, ships an ambient loop that is not a *song*, and
produces an unauditable render; a with-skill run synthesises a structured rhyming song
locally, ducks it under the narration at the fixed mix level, attaches a license
record, and passes `scripts/check-rhyming-song.py` — so the deliverable is present, a
real song, mixed correctly, and auditable. Licensing is one of the plan's zero-tolerance
targets (plan §12).

## 1. The background rhyming song is a required deliverable

Every video — **all pillars, no exemption** — carries one **background rhyming song**
mixed as a *ducked bed under the narration* (production order requires it; qa-reviewer
verifies it). It must be a *song*, not an ambient loop: a **verse/chorus structure**, a
**rhyme in the lyric**, and a **steady beat** appropriate to ages 2–6. Prefer producing
it (original, deterministic — §2); otherwise select a clearly licensed track that
permits monetised YouTube use. Record its license like any other audio asset, name it
explicitly in the asset manifest, and prove it is present with the bundled checker
(§5). It is a named deliverable, never optional scene dressing.

## 2. Produce it locally and deterministically

Default to **original**, generated offline — there is no network and no licensed
library, so selection is the fallback, not the default. Synthesis with the **Python
standard library** (`wave`/`math`/`array`, no third-party deps) or `ffmpeg` is both
license-clean and reproducible, and runs on the plain `python3` on PATH:

`python3 scripts/make-rhyming-song.py <seconds> assets/music/rhyming-song-bed.wav`

It writes a verse/chorus bed in a fixed key and metre with a language-neutral hummed
hook, then prints the lyric sheet and a ready license-record stanza. Read
`references/rhyming-song-guide.md` for the musical constraints (verse/chorus, rhyme
scheme AABB/ABAB, 2–4 line phrases, ~90–110 BPM) and the fallback selection rules. Keep
the tempo, key, and seed fixed so two runs of the same duration yield the same file.

## 3. One bed per run — bilingual by construction

Produce **one** rhyming-song bed per run and mix it into **both** the EN and HI renders
(same asset, one license record). The bed is ducked under narration at ~0.18 gain, so
intelligible lyrics are masked anyway; its rhymed hook is language-neutral
(`la`/`tra`-style syllables), and the *words* that carry language live in the narration
and subtitles, not the bed. This keeps the two language tracks in parity (QA compares
like-for-like) and halves the licensing surface. Only when a pillar places the song
**in the foreground** (a rhymes/songs video) do you render a per-language sung track,
recording one license record per track.

## 4. Fit the scene, duck the voice

Keep music under narration in the mix: `video-assembly` Stage-3 applies `volume=0.18`
to the song and sums it with the voice (`amix`). Never raise the bed to compete with the
voice, and keep SFX gentle — sudden loud stingers are a child-safety concern (plan §9)
and a loudness-check failure (target −14 LUFS integrated, TP ≤ −1 dBTP).

## 5. Record the license and prove the song is present

For each audio asset append `asset`, `source`, `license_type`, `license_url`,
`attribution_text`, `acquired_date`, `model_or_track_version` — the audit trail QA
reads; a missing record means the asset does not ship. Then assert the required song
exists, is named as the rhyming song, and carries its record:

`python3 scripts/check-rhyming-song.py <asset-manifest.json>` — prints PASS/FAIL and
exits non-zero if the bed is absent from `assets/music/*`, is unlicensed, or its file
is missing.

## 6. Output

`assets/music/*` (including the required background rhyming song),
`assets/sound_effects/*`, and `license-records.json` (consumed by the asset manifest
and by `quality-review`). Validate records with
`python3 scripts/check-licenses.py license-records.json` and read
`references/license-record-schema.md` for the schema and acceptable license types.
