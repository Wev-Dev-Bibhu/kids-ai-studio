# Rhyming-song guide (background bed for ages 2–6)

Read this when producing or selecting the required background rhyming song, when
deciding the EN/HI rendering, or when a pillar seems like it might be exempt.

## What counts as a "rhyming song"

An ambient loop with no words does **not** count. A song for 2–6 year-olds is:

- **Verse / chorus**, not one flat section. The chorus returns with the same words so
  a child can join in — repetition is a feature at this age, not padding (script-writing
  says the same).
- **A rhyme** on the line endings. **AABB** (couplet) is the default: two lines rhyme,
  then two new lines rhyme. **ABAB** is the alternative when the melody already pairs
  phrases. A rhyme must work *to the ear*, not just on paper — the hindi-adaptation
  guide makes the same demand (match the beat, not the spelling).
- **A steady beat** a child can clap to — one clear pulse, **~90–110 BPM**, 4/4.
  Nursery rhymes have carried this rhythm for centuries, and music + rhyme is
  documented to help early language and spatial reasoning — which is why the channel
  requires it (not optional scene dressing).
- **Short phrases** — 2–4 lines per section, concrete words, one idea per line.

## Deterministic local production (the default)

There is no network and no licensed library, so **produce, don't shop**. Synthesise
the song offline with the Python **standard library** (`wave`/`math`/`array` — no
third-party packages, so it runs on the plain `python3` on PATH) or with ffmpeg:

    python3 scripts/make-rhyming-song.py <seconds> assets/music/rhyming-song-bed.wav

`make-rhyming-song.py` writes an 8-bar verse/chorus loop in C major at a fixed tempo
with a language-neutral hummed hook; a fixed seed means the same duration yields the
same file (byte-reproducible). It prints the lyric sheet (with `rhyme_group: A/B`) and
a ready license-record stanza. Editing the melody tables in the script is the
sanctioned way to retune it; keep tempo/key/seed fixed so renders stay comparable.

| Constraint | Value |
|---|---|
| Metre / tempo | 4/4, ~100 BPM (steady, clappable) |
| Key | major — C major pentatonic by default (no harsh intervals) |
| Structure | verse (AABB) → chorus (returns), looped |
| Phrase length | 2–4 lines per section |
| Vocal hook | language-neutral hum (`la`/`tra` syllables) |
| Mix role | ducked bed under narration (`video-assembly` Stage 3) |

## Selection is the fallback

Only if synthesis is genuinely impossible, fall back to (b) CC0 / public-domain, then
(c) an explicitly-licensed library track permitting monetised YouTube use, in that
order. "Royalty-free" with no license file is not evidence, and an unlicensed track
never ships (media-producer principle).

## EN vs HI: one bed per run

Produce **one** rhyming-song bed per run and mix it into **both** language renders:

- It is a *background* bed ducked at ~0.18 — intelligible lyrics are masked under
  narration anyway, so per-language vocal tracks add cost with no audible benefit.
- The rhymed hook is **language-neutral** (`la`/`tra`/hum); the words that carry
  language live in the narration and subtitles, already produced per language.
- One asset → one license record → half the licensing surface, and the EN and HI
  tracks carry *identical* music, so QA compares like-for-like in a parity check.

Exception: when a pillar puts the song **in the foreground** (a rhymes / songs video
where the song *is* the programme), render a per-language sung track and record one
license record per track; document the exception in the manifest.

## Every pillar, no exemption

The requirement applies to **all four pillars** — educational, rhymes & songs, moral
stories, fun & entertainment. Rhymes/songs already carried a bed; the other pillars
now must too, because the bed is part of the channel's identity and its licence must
be as auditable for an educational video as for a rhyme. There is **no exempt
pillar**. The production order records the requirement; media-producer satisfies it;
qa-reviewer verifies it — for every run.

## Ducking under the narration

Mix the song as a bed, not a competitor. `video-assembly` Stage 3 applies
`volume=0.18` to the song and sums it with the voice (`amix`), then loudness-normalises
to −14 LUFS integrated / TP ≤ −1 dBTP. Never raise the bed to fight the voice; keep
SFX gentle — sudden loud stingers are a child-safety concern (plan §9) and a loudness
failure.

## License record obligation

The song is an audio asset like any other: append `asset`, `source`, `license_type`,
`license_url`, `attribution_text`, `acquired_date`, `model_or_track_version` to
`license-records.json`, and name it explicitly in the asset manifest's music entry.
For an original synthesized bed: `license_type: "original"`, `source` names the
script, `license_url: null` is correct. Then prove presence with
`python3 scripts/check-rhyming-song.py <asset-manifest.json>`.
