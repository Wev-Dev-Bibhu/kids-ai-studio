# QA check thresholds

| Check | Automated by | Pass condition |
|-------|--------------|----------------|
| Loudness | ffmpeg ebur128 / loudnorm | integrated −14±1 LUFS; true peak ≤ −1 dBTP |
| Clipping | ffmpeg astats | no sample at 0 dBFS; count 0 |
| Subtitle timing | ffprobe + SRT parse | all cues within render duration; drift ≤ 0.5 s |
| ASR vs script | whisper-cli -oj + diff | WER ≤ 0.15 per segment (names/onomatopoeia excluded) |
| Language parity | manifest | count(en audio) == count(hi audio) == count(scenes) |
| Made-for-Kids | metadata check | status.selfDeclaredMadeForKids == true |
| Licensing | check-licenses.py | every asset documented |
| Child-safety | LLM | no dangerous imitation / fear / harmful behaviour |
| Visual continuity | LLM | characters on-model; no inappropriate frames |

## Repro commands

Every FAIL must carry the exact command that reproduces it (e.g.
`ffmpeg -i renders/en.mp4 -af ebur128=peak=true -f null -`). "Unverified" is a FAIL,
not a WARN: a check that did not run proves nothing.
