---
name: topic-research
description: |
  Methodology for generating and ranking age-appropriate topic ideas for a kids' channel — curriculum value, variety, originality against existing channels, and pillar fit — producing a ranked topic.json. Use when starting a new video, when the content pipeline needs candidate topics, when refreshing a pillar that has gone stale, or when asked to avoid copying other channels.
x-fleetsmith-origin: human
---

Methodology skill for the **content-author** agent (work type #1). It produces
`topic.json` — ranked candidates with a rationale each — for one content pillar,
grounded in the channel's curriculum and prior analytics, and explicitly filtered
for originality so no other channel's video is copied. Scope note: serves
content-author only; the ranking artifacts it emits are cross-checked later by
qa-reviewer via `quality-review`.

**With this skill vs without:** a without-skill run free-associates topic titles; a
with-skill run produces a scored, deduplicated candidate set tied to a pillar and a
reusable template, each candidate carrying a one-line rationale a human can audit —
and it rejects derivative ideas *before* any script is written.

## 1. Ground the request

Read the production order (`production-order.json`) for the target **pillar**
(plan §2: educational / rhymes & songs / moral stories / fun & entertainment), the
**template** to reuse, and the **language targets**. A topic that ignores the pillar
recycles the wrong identity; one that ignores the template cannot reuse approved
assets.

## 2. Generate candidates (aim for 3× what you need)

Produce candidates by mixing *curriculum facets* (numbers, colors, animals, shapes,
emotions, good habits) with a *delivery form* (song, story, guessing game). Ten to
fifteen raw candidates beats three precious ones — ranking needs a field to rank.

## 3. Score each candidate (plan §6.1)

Score 1–5 per axis and keep the weighted total in `topic.json`:

| Axis | Weight | 5 means | 1 means |
|------|--------|---------|---------|
| Age fit (2–6) | 0.30 | concrete, safe, graspable | abstract or scary |
| Learning value | 0.25 | teaches one clear concept | mere flashing |
| Variety vs recent | 0.20 | new facet/template | near-repeat of last 3 |
| Originality | 0.25 | distinct angle of our own | copies a known channel |

## 4. Originality screen (do not skip)

Originality is a requirement, not a tie-breaker (content-author principle). For each
survivor: name the closest known treatment, then state what is *materially different*
(concept, character, song, visual). "Same topic, our character" is not enough — write
the differentiator explicitly or drop the candidate. Never reproduce another
channel's title, thumbnail concept, lyrics, or characters.

## 5. Output — `topic.json`

One record per candidate: `id`, `pillar`, `title`, `hook`, `learning_goal`,
`scores{...}`, `weighted_total`, `closest_treatment`, `differentiator`,
`recommended`. Rank by `weighted_total`; put the top candidate first and say why.
Read `references/ranking-rubric.md` when a score is contested or you need the worked
example of an originality rejection.
