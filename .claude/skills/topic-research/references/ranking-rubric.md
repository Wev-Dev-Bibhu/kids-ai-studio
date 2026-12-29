# Topic ranking rubric (worked)

## Scoring anchors

Weighted total = 0.30·age + 0.25·learn + 0.20·variety + 0.25·originality.
Keep the four raw scores so a human can re-weight without re-ranking.

| Candidate | age | learn | variety | orig | total |
|-----------|-----|-------|---------|------|-------|
| Colour hunt with bunny | 5 | 5 | 3 | 5 | 4.60 |
| ABCs again | 4 | 3 | 1 | 2 | 2.65 |

## Originality rejection example

Candidate: "Wheels on the bus" — closest treatment: a well-known nursery rhyme on
many channels. Differentiator must be *material*: e.g. original bilingual lyrics,
an original character, or a genuinely different teaching angle. "Our art style" is
not material — reject and replace. Record the rejection and its reason so the
choice is auditable.

## Variety heuristic

Read the last ~10 `topic.json` records; penalise any facet delivered by the same
form (a third counting song in a row scores variety 1). Variety protects retention
without copying competitors.
