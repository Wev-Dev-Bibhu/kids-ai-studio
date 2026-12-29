# Hindi verification checklist

## Per-segment checks

- [ ] Register consistent with declared `register` (no आप/तुम mix).
- [ ] No Sanskritised/bureaucratic wording a 2–6 year old would not know.
- [ ] Gendered agreement correct and consistent (गया/गई, अच्छा/अच्छी).
- [ ] Metre (मात्रा) preserved for rhyme/song pillars.
- [ ] Devanagari clean: matras, conjuncts, anusvara/chandrabindu, danda (।).
- [ ] No Roman transliteration or mixed digits.
- [ ] ASR of the Hindi audio matches the script text (excluding names).
- [ ] Pronunciation matches the recorded medium voice (`hi_IN-pratham-medium` /
  `hi_IN-priyamvada-medium` / `hi_IN-rohan-medium`).

## Register decision table

| Situation | Choose | Why |
|-----------|--------|-----|
| Narrator to child | तुम | warm, familiar |
| Two characters | match relationship | consistency |
| Formal lesson | never आप by default | feels distant at this age |

## Worked defect example

Script: "बंदर ने कहा, मैं अच्छा हूँ।" — if the monkey is female and the line is
addressed to her, "अच्छा" should be "अच्छी". Verdict: FAIL, scene id cited, quote +
corrected form. Report the fix; never edit the script yourself.

## What this skill does NOT own

Visual continuity, loudness, subtitle sync, and Made-for-Kids are `quality-review`'s;
report only the Hindi defects here and let the parent report carry them.
