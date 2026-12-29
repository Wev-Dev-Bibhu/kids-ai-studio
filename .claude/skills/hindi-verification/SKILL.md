---
name: hindi-verification
description: |
  Focused verification of Hindi register, pronunciation, gendered forms, rhyme, and Devanagari transliteration for a kids' video — a top quality risk in this domain. Use when reviewing a bilingual render, when Hindi narration or subtitles must be checked against the script, or when deciding whether a Hindi passage is natural rather than literal.
x-fleetsmith-origin: human
---

Verification skill for the **qa-reviewer** agent (covers the Hindi half of work
type #3 and brief §5 risk #2 — the domain's flagged top quality risk). It checks
Hindi register, pronunciation, gendered forms, rhyme, and Devanagari in narration
and subtitles against the script, independently of the content-author who wrote
it. Scope note: serves qa-reviewer; kept as its own skill so the Hindi risk stays
traceable and testable in the spec (resolved decision #3).

**With this skill vs without:** a without-skill review waves through Hindi that is a
literal translation, wrong-register, or mispronounced; a with-skill run checks the
*actual* Hindi against the script and the *actual* audio, and reports specific,
quotable defects — the difference between "Hindi is fine" and "segment 7 mixes आप with
the rest and three gendered forms are wrong".

## 1. Register

Confirm a single, consistent children's register across all segments (तुम vs आप held
throughout); flag Sanskritised or bureaucratic words a child would not know. Compare
against `script-hi.json`'s declared `register`.

## 2. Pronunciation

Listen to / ASR-transcribe the Hindi audio (`whisper-cli -l hi`) and compare with the
script's Devanagari. Hindi narration is generated with one of the medium voices
`hi_IN-pratham-medium`, `hi_IN-priyamvada-medium`, or `hi_IN-rohan-medium`; verify the
audio against the script regardless of which was used. Flag mispronounced proper nouns,
conjuncts, and numbers; cite the scene id and the offending word.

## 3. Gendered forms

Check verb/adjective/pronoun agreement (गया/गई, अच्छा/अच्छी) matches each character and
noun, consistently across segments. This is the most common natural-ness defect.

## 4. Rhyme and rhythm

Where the master has rhyme/beat, confirm the Hindi preserves metre (मात्रा) rather than
forcing a literal-sound rhyme. A broken beat in a song is a FAIL for a rhyme-pillar
item.

## 5. Devanagari

Correct conjuncts, matras, anusvara/chandrabindu, and punctuation (।); no stray Roman
transliteration; numbers rendered consistently (Devanagari vs Arabic as the channel
decides).

## 6. Output

A structured Hindi-verification block: per-segment PASS/FAIL/WARN with a quote and the
evidence (script line vs ASR output). Read `references/hindi-checklist.md` for the full
checklist, register table, and worked defect examples.
