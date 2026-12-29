---
name: hindi-adaptation
description: |
  Methodology for transcreating an English kids' script into natural Hindi — children's register, rhyme and rhythm, correct gendered forms, clean Devanagari — rather than word-for-word translation, producing script-hi.json. Use when an English master script needs a Hindi version, when the Hindi reads as literal or wrong-register, or when Hindi rhyme/rhythm has broken.
x-fleetsmith-origin: human
---

Methodology skill for the **content-author** agent (work type #3). It produces
`script-hi.json` as a transcreation of the English master: natural children's
register, adapted rhyme/rhythm, correct gendered forms, and clean Devanagari —
never a literal translation. Scope note: serves content-author; Hindi register and
pronunciation are independently re-checked by qa-reviewer through
`hindi-verification` (brief §5 risk #2).

**With this skill vs without:** a without-skill run word-for-word translates, which
yields stiff, wrong-register Hindi with broken rhyme; a with-skill run rewrites for a
child listener — keeping meaning *and* metre — and returns the **same segment count**
as the English master so the two language tracks stay in parity.

## 1. Transcreate, don't translate

Start from meaning and intent, not from English words. You may change idioms,
examples, and imagery to what a Hindi-speaking child recognises, but never change the
story events or the moral — the storyboard is shared (one approved master yields both
versions).

## 2. Keep segment parity

Emit exactly one Hindi segment per English segment, keyed by the same `id`. This is
what lets `voice-generation` and `video-assembly` build both tracks from one
storyboard. A missing or extra segment is a parity failure `hindi-verification` flags.

## 3. Children's register

Use warm, direct, spoken Hindi a child hears at home; pick **one** address register
and hold it (decide तुम/आप once, record it as `register`). Avoid Sanskritised or
bureaucratic vocabulary; keep sentences short like the English. See
`references/hindi-register-guide.md` for the register decision table.

## 4. Gendered forms and agreement

Hindi encodes gender in verbs, adjectives, and pronouns (गया/गई, अच्छा/अच्छी). Match
the *character's* gender and the noun's grammatical gender, consistently across
segments. Gender slips are the most common natural-ness defect and exactly what
`hindi-verification` re-checks.

## 5. Rhyme and rhythm

Preserve the **metre (मात्रा count) and beat**, not the English sounds. Find a Hindi
rhyme with the right matra weight; if none fits without forcing, rephrase the line but
keep the meaning. Forced rhyme reads worse than honest prose.

## 6. Output — `script-hi.json`

Same shape as `script-en.json`, `text` in Devanagari, plus `register` and
`rhyme_group` per segment. Punctuation (।), matras, and conjuncts must be clean
Devanagari — no Roman transliteration left in. Read
`references/hindi-register-guide.md` when a register or rhyme decision is hard or a
gendered form is ambiguous.
