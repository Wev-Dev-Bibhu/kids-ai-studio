# Handoff: qa-reviewer -> studio-coordinator

- **Task:** Present the **video-005 v3-dialogue** approval package at the human gate (run `bibhuti-20261229T144500Z`) — Hindi-only, realistic Blender 3D with per-character dialogue voices, narration-based emotion timelines, 33 ms lip-sync, and armature-rigged + image-PBR characters.
- **Status:** ready

## Objective
Take the independently verified v3-dialogue approval package (render + `qa-report.json` pass 3 + metadata preview) to the human approval gate. **Recommendation: READY** (pass-with-findings: 37 PASS / 6 WARN / 0 FAIL). Do NOT upload; the approval gate stays CLOSED until an explicit human approval record exists.

## Output format
- `projects/video-005/qa-report.json` — pass 3 (already written): 43 checks, verdict `pass-with-findings`, recommendation `READY`, D1–D16 adjudicated, `hindi_verification` block, `open_for_human_gate`.
- `projects/video-005/metadata/{metadata.json,thumbnail.jpg}` — updated for v3 (thumbnail regenerated from the v3 render).
- `_fleet/local/handoffs/08-qa-reviewer-to-studio-coordinator.md` — this handoff.
- Ledger row **R10 -> done**; R11 (human approval gate re-present) pending.
- At the gate: present READY + the human-gate questions; on an explicit approval record, deterministic publish via publishing-prep (private first, then public/schedule), `madeForKids=true`, `containsSyntheticMedia=false`, defaultLanguage hi, thumbnail 1280x720.

## Sources and tools
- **Approval package:** `projects/video-005/renders/video-005-hi.mp4` (193.417 s, 4642 frames, 1280x720 24 fps h264+AAC 48 kHz, -14.0 LUFS, TP -1.74, no burned captions); `projects/video-005/qa-report.json`; `projects/video-005/metadata/metadata.json`; `projects/video-005/metadata/thumbnail.jpg`.
- **Supporting:** `projects/video-005/subtitles/hi.srt` (15 cues verbatim, sidecar); `projects/video-005/asset-manifest.json` (v3: dialogue_pipeline, voice_cast, per-scene dialogue_track/realism_checks, D1–D16); `projects/video-005/license-records.json` (4 assets, Kokoro WARN); `projects/video-005/clips/scene-001..015.{mp4,qa.json}`; `projects/video-005/audio/` (15 scene wavs + `_visemes.json`/`_emotions.json`, `dialogue/<sid>/`, `dialogue-fit.json`).
- **Re-run checkers:** `python3 .opencode/skills/music-and-licensing/scripts/check-licenses.py projects/video-005/license-records.json` (OK 4 assets); `python3 .opencode/skills/music-and-licensing/scripts/check-rhyming-song.py projects/video-005/asset-manifest.json` (PASS 2 beds); `python3 projects/video-005/validate_storyboard_hi.py` (exit 0).
- **QA evidence (temp):** `/private/var/folders/fb/h8n29yln2454jqztfn7f7k9w0000gn/T/opencode/v5qa3/` (midpoints.png, joins.png, thumbs/, asr/).
- **Prior handoffs:** `07-media-producer-to-qa-reviewer.md`, `06-content-author-to-media-producer.md`.

## Boundaries
- **Stop at the approval package** — do NOT upload, do NOT open the gate, do NOT edit media.
- Hindi-only run: `narration.en` is intentionally absent — not a defect.
- Do not edit `storyboard.json` / `script-hi.json` (validated contract) or prior handoff/ledger rows.

## Context digest
- **v3-dialogue verified independently (artifacts, not claims):**
  - **Two distinct locked voices, no narrator:** 15/15 one turn/scene, speaker == character_id, narration.hi == joined turns. tunnu→hm_psi (013 scenes: 001–005,008,009,011,012,014), diya→hf_beta (006,007,010,013,015). No hf_alpha (only 2 explanatory manifest notes). Measured median f0: tunnu 128.3–134.8 Hz (mean 131.9) vs diya 179.8–187.9 Hz (mean 182.4).
  - **Emotion + 33 ms lip-sync:** 15/15 `.qa.json` `realism_checks.narration_based_emotion` == emotion-JSON cue count (91 total, 4–11/scene) and `lipsync_visemes` == viseme-JSON cue count (101–122/scene). All 15 visemes `acoustic_tight_33ms`, lead_in_shift 0.2 s, base 0.033 s, 0 overlaps. Emotion cues match lines (s008 ends sad, s009 opens sad, questions→curious, chorus excited/happy); D14 word-start fix verified (देखो/चारों no longer false sad).
  - **Realism + rig:** 15/15 21-key `realism_checks` — 12 bool rules true except `planar_reflection` false on the 10 dry sunny_hill/magic_forest scenes (D11), `hdri_sky` truthy (D12), particles=28, grass_tufts=70, `armature_rig=true`, `bone_count=11`, `image_pbr_maps=true`, `burn_subtitles=false`; decision=pass ×15. Midpoint frames: characters assembled (no detached limbs after D16 rig fixes), textured bark/fur PBR visible, one lead per shot. Still stylised "Pixar-junior", not photoreal (human gate).
  - **3D motion:** 312/312 unique frames ×15; frame-diff mean 0.60–3.29, 311/311 non-zero transitions; shift-residual ratio 1.000 (non-rigid, not pan); assemble inputs = 15 clips (0 stills); render-summary 15/15 attempt=1 failed=[] 1789 s.
  - **AV:** 193.416667 s / 4642 frames, 1280x720 24 fps h264 yuv420p + AAC 48 kHz stereo; -14.0 LUFS, LRA 3.1, TP -1.74 dBFS, flat factor 0, 0 silence events; fade 0→150 / 86→14; no burned captions (no subtitle stream); hi.srt 15 cues verbatim == narration == joined turns == script; 4 xfade joins clean. Scene wavs 13.000 s, RMS −15.76..−17.56 dBFS; max spoken 12.288 s ≤ 12.35 budget (D15 nudges 0.991–1.101).
  - **Bed + licensing:** rhyming song present in final mix (corr 0.064–0.176; ducked −38.8/−38.5, gentle −35.4 s011, chorus −32.7/−31.0 s012/s014, back −38.8). Checkers OK (licenses 4 assets, rhyming-song PASS 2 beds, validator exit 0).
  - **Hindi PASS** (तुम register, आप=0, first-person gender forms correct, Devanagari clean, chorus s012==s014 verbatim, 3-way parity 15/15, no onomatopoeia). Child safety PASS. Metadata made_for_kids=true, contains_synthetic_media=false (explicit), defaultLanguage hi, updated for v3; thumbnail regenerated from v3 render t=8.5 s.
- **6 non-blocking WARNs:** ASR Perso-Arabic/Latin limitation; पहाड़ी gender nuance (chorus बोले / s04 कहा); acoustic-derived (33 ms) lipsync approximate; Kokoro licence unverified offline; D5/D10 stylised look + D11/D12 applicability + D13–D16 adjudicated; thumbnail system-font render.
- **New deviations adjudicated:** D13 v3 dialogue re-render (ACCEPT), D14 emotion_timeline fixes (ACCEPT), D15 5 speed nudges (ACCEPT), D16 armature rig + image PBR + 2 rig fixes (ACCEPT; look human-gate confirm).

## Failed approaches
- **Do NOT fail the run for missing English** — Hindi-only override; `narration.en` intentionally absent.
- **Do NOT use bundled `validate-storyboard.py`** — fails on HI-only by design; use `projects/video-005/validate_storyboard_hi.py`.
- **System python3 lacks numpy/PIL** — use `.venv/bin/python3`; swift available for CoreText Devanagari thumbnail overlay (`render_text.swift` copied into v5qa3/thumbs).
- As before: whisper ggml-base `-l hi` emits Perso-Arabic/Latin, not Devanagari → pronunciation WER not computable (WARN, environment limitation).

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-005/qa-report.json` | QA pass 3 (v3-dialogue): 43 checks, 37 PASS / 6 WARN / 0 FAIL, READY, D1–D16 adjudicated | final |
| `projects/video-005/renders/video-005-hi.mp4` | final Hindi render, 193.417 s, 1280x720 24 fps, h264+AAC 48 kHz, -14.0 LUFS, TP -1.74 (v3-dialogue) | final |
| `projects/video-005/metadata/metadata.json` | metadata updated for v3 (run_id, voices, qa_note, open_warnings D13–D16) | final |
| `projects/video-005/metadata/thumbnail.jpg` | thumbnail regenerated from v3 render t=8.5 s (CoreText Devanagari shaping) | final |
| `projects/video-005/subtitles/hi.srt` | 15 cues verbatim, sidecar only | final |
| `projects/video-005/clips/scene-001..015.{mp4,qa.json}`, `audio/`, `asset-manifest.json`, `license-records.json` | v3 media + provenance + licences | final |
| `/private/var/folders/…/T/opencode/v5qa3/` | QA evidence (midpoints.png, joins.png, thumbs/, asr/) — temp | temp |

## Acceptance criteria
- [ ] Human gate presented with READY recommendation + open questions; gate remains CLOSED; nothing uploaded.
- [ ] On explicit human approval: deterministic publish via publishing-prep (private first), madeForKids=true, containsSyntheticMedia=false, defaultLanguage hi, thumbnail 1280x720.

## Open questions
- Accept the v3 armature-rigged + image-PBR "Pixar-junior" look (D16/D5/D10) as final? (worth a fresh human visual check vs v2?)
- Accept D14 emotion-keyword/quote tooling fixes and D15 speed nudges (max scene-002 1.101)?
- Confirm पहाड़ी gender nuances (chorus 'पहाड़ी बोले', s04 'पहाड़ी ने फिर कहा')?
- Accept D1 (echo FX omitted), D4 (Kokoro licence WARN), D11 (planar N/A), D12 (hdri_sky naming)?
- Accept 193.4 s (-0.8% vs 195.0 target from 4 xfades)?
