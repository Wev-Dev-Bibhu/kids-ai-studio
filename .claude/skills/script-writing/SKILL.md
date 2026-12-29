---
name: script-writing
description: |
  Methodology for writing a short, child-friendly English master script (ages 2-6) with narration, dialogue, rhyme or moral structure, producing script-en.json. Use when a ranked topic needs a script, when rewriting for simpler language, when fixing a moral that reads as endorsing the bad behaviour, or when a script must be shortened to the 3-6 minute target.
x-fleetsmith-origin: human
---

Methodology skill for the **content-author** agent (work type #2). It turns a
ranked topic into the single English master script (`script-en.json`) with
narration, dialogue, and rhyme/moral structure appropriate for ages 2-6. This
master is the source of truth for both languages. Scope note: serves
content-author; the moral/safety framing is verified downstream by qa-reviewer.

**With this skill vs without:** a without-skill run writes a generic blurb at adult
reading level; a with-skill run hits a word budget derived from the 3–6 minute
target, keeps sentences short enough for a 2–6 year old, and structures the moral so
the *consequence* teaches it — never a script whose moral endorses the bad behaviour.

## 1. Budget the length from the target

Narration for this age runs ~100–130 words/min. The 3–6 minute target (plan §2)
therefore means roughly **300–780 spoken words**. Record `target_minutes` in
`script-en.json` and keep `word_count` inside the budget: an over-budget script
forces the storyboard to cut scenes later — cut words now, not scenes then.

## 2. Language rules (ages 2–6)

- Sentences ≤ ~7 words; one idea per sentence.
- Prefer concrete, one-to-two-syllable words; avoid abstraction and sarcasm.
- Repetition and rhyme are features here (they aid memory), not padding.
- Speak directly to the child ("Look! A red ball.") — second person, present tense.

## 3. Structure

`hook` (grab attention in one line) → `concept/conflict` → `repetition or rhyme
build` → `resolution` → `moral` → `outro` (sign-off + next-time hint). Rhymes and
songs keep a steady beat so the Hindi adaptation can preserve the metre.

## 4. The moral must show consequence

The domain's worst safety failure is a **safety inversion**: a story whose surface
moral ("sharing is good") is contradicted by the plot (the sharer is punished). Make
good behaviour produce a visible good outcome and bad behaviour a visible *mild*
consequence — never fear, injury, or dangerous imitation (plan §9). No bullying, no
scary imagery, no "run away and hide" lessons.

## 5. Output — `script-en.json`

Fields: `id`, `title`, `pillar`, `target_minutes`, `word_count`, `segments[]`
(each `{speaker, text, rhyme_group?}`), `moral`, `safety_notes`. One approved master
feeds both languages, so completeness here is what keeps EN and HI in parity. Read
`references/age-language-guidelines.md` when a line's reading level is borderline,
when you need the vocabulary/sentence-length tables, or when writing a rhyme/song.
