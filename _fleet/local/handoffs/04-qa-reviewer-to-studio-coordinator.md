# Handoff: qa-reviewer -> studio-coordinator

- **Task:** Present the video-004 QA verdict and the human approval package at the gate (stop-at-approval; no upload). Record the human decision in the approval gate; do NOT publish.
- **Status:** ready

## Objective
Take the completed QA report + approval package for `video-004` (bilingual EN+HI live-cartoon episode, run `bibhuti-20261225T145020Z`) and put it in front of the human reviewer at the approval gate. QA verdict is `pass-with-findings`, recommendation **READY** (0 FAIL, 6 WARN). The gate decides approved/rejected; publishing happens only after a valid approval record exists.

## Output format
- Read `projects/video-004/qa-report.json` (verdict, 31 checks, hindi_verification, review_package, blockers[], failures[]).
- Present `projects/video-004/metadata/metadata.json` + `metadata/thumbnail.jpg` as the metadata preview.
- If the human approves, write the approval record per `studio-workflow` (approver, timestamp, decision:"approved") keyed on run id `bibhuti-20261225T145020Z`; then `publishing-prep/scripts/publish.py ... --run-id bibhuti-20261225T145020Z --privacy private` (private-first) and only later public/scheduled. No approval record => publish.py refuses public/scheduled (hard gate).
- Update ledger R4 + workflow state when the gate resolves.

## Sources and tools
- Report: `projects/video-004/qa-report.json`
- Metadata preview: `projects/video-004/metadata/metadata.json` (made_for_kids=true, contains_synthetic_media=false, categoryId 27, defaultLanguage en, localizations.hi.title present)
- Thumbnail: `projects/video-004/metadata/thumbnail.jpg` (1280x720, qa-built from images/scene-001.png)
- Renders: `projects/video-004/renders/video-004-en.mp4` (100.7 MB, 178.400 s) and `projects/video-004/renders/video-004-hi.mp4` (102.5 MB, 178.400 s)
- Manifest: `projects/video-004/asset-manifest.json`; licenses: `projects/video-004/license-records.json`
- Subtitles: `projects/video-004/subtitles/{en,hi}.srt`
- Re-verify anytime (exit codes): `python3 .opencode/skills/music-and-licensing/scripts/check-rhyming-song.py projects/video-004/asset-manifest.json` (exit 0); `check-licenses.py projects/video-004/license-records.json` (exit 0); `python3 .opencode/skills/storyboard-planning/scripts/validate-storyboard.py projects/video-004/storyboard.json` (exit 0).

## Boundaries
- Do NOT upload/publish or alter the human approval gate from this handoff — qa-reviewer stopped at the approval package. Only the human gate can approve.
- Do NOT edit renders/scripts/manifest/license-records. If the gate rejects, route fixes to media-producer via the orchestrator; do not patch artifacts in place.
- Do NOT delete or rewrite prior handoffs / ledger rows.

## Context digest
- **Verdict: pass-with-findings, recommendation READY, 0 FAIL / 6 WARN, blockers [] / failures [].** All automated checks ran; every check has PASS/WARN/FAIL (none skipped).
- **Live cartoon VERIFIED independently.** 15/15 scenes are genuine LTX-Video I2V clips: 360/360 unique frames per clip; sampled frame-to-frame mean-abs-diff 11-76/255; a best-global-shift test gives residual ratio 0.88-1.00 (non-rigid character/environment motion, NOT pan/zoom of a still); raw clips 97f@16fps, seeds 5001-5015, 0 retries; render.log uses the 15 live `_scenes/*.mp4` clips and 0 keyframe stills => no static fallback. Scene-013/007/015 (lowest motion) inspected: all visibly moving (head tilt/stand).
- **AV/loudness:** EN -14.34 / HI -14.41 LUFS, TP -1.28/-1.34 dBTP, flat factor 0.000000, both 178.400 s (video + audio), 1920x1080 30 fps h264 + AAC 48 kHz mono, 0 silence events; 30/30 scene audio non-silent. Rhyming-song bed present + licensed + measurably ducked (ducked -38.7 dB, chorus lift -31.0 dB, swell -33.9 dB; voice ~-14 dB). Subtitles: 15+15 cues == storyboard narration verbatim; no double caption at xfade joins (verified on frames); Devanagari shaped OK.
- **Hindi:** PASS (skill hindi-verification). Register तुम held (standalone आप = 0); gender agreement consistent (एली fem, बोबो masc); chorus metre/rhyme preserved (transcreation, not literal); Devanagari clean; fastest HI scenes (LS 0.612-0.743) at normal 2.58-2.66 wps and not truncated. Pronunciation WARN only: whisper ggml-base emits Perso-Arabic for Hindi (env limitation); transliterated output tracks script.
- **EN ASR:** overall WER 0.033, all 15 scenes <=0.133.
- **Child safety:** PASS (ages 2-6; no dangerous imitation/fear/bullying; moral matches consequence). **Originality:** PASS (original bobo/ellie designs + new discovery-trail story).
- **Metadata policy:** made_for_kids=true; contains_synthetic_media=false with explicit rationale (content_type=animation, stylised cartoon per repo policy; synthetic elements listed but below the 'realistic synthetic content' threshold). Decision recorded, not defaulted.
- **6 non-blocking WARNs for the human reviewer to see:** (1) duration 178.4 s vs 180 s band floor (-0.9%, 2x0.8 s declared xfade overlap; content complete); (2) live-cartoon look-fidelity — composite keyframes hold the locked portrait pose, all motion from I2V; (3) generated-artifact visual deviations — scene-008 end ~3 s tilts to a starry deep-blue sky + distant tower silhouette, scene-010 pan_up leaves characters out of frame ~6 s, scene-012 rainbow in background not Ellie's trunk, Bobo fur hue-remap (cream chest/paws), Ellie inner ears pink not mint-green; (4) Piper per-voice model licence UNVERIFIED offline; (5) Apple system fonts for burned captions undocumented; (6) whisper base Hindi ASR Perso-Arabic.
- **Thumbnail:** present (1280x720) — built by qa-reviewer from the scene-001 keyframe + bilingual title; confirm channel branding before upload.

## Failed approaches
- When verifying motion, reading the manifest (`live_i2v: true`) is NOT evidence — it was independently confirmed by framemd5 (360/360 unique), frame-diff, and a best-global-shift residual test on the delivered `_scenes` clips. (Do not accept a manifest flag alone on a re-review.)
- First EN ASR pass compared time-windowed whisper segments to scene windows and got a spurious WER ~0.38 because whisper segments don't align to scene cuts; per-scene transcription of `audio/en/scene-0NN.wav` is the clean method (WER 0.033).
- First EN WER run over-counted dialogue quotes (curly quotes left `-whoa` tokens); normalise curly quotes before WER.
- NOTE: `renders/live/scene-0NN_raw.mp4` is 1920x1080 (animate_i2v.py upscales at save); the GENERATION config is 768x448 (manifest animation.width/height). Not a defect — don't trip on the raw file dimensions.
- scene-010 characters leaving frame ~6 s is the declared `pan_up` motion_prompt, not a bug.
- scene-008's starry sky + tower is a real generated artifact (tilt reveals it) — it is NOT in the storyboard; flagged as a WARN.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| projects/video-004/qa-report.json | QA report (verdict pass-with-findings, recommendation READY, 31 checks: 25 PASS / 6 WARN / 0 FAIL, hindi_verification, review_package) | final |
| projects/video-004/metadata/metadata.json | Approval-package metadata (title EN/HI, descriptions, tags, categoryId 27, made_for_kids=true, contains_synthetic_media=false + rationale, links to renders/qa-report, open warnings) | final |
| projects/video-004/metadata/thumbnail.jpg | 1280x720 thumbnail (keyframe + bilingual title) | final |
| projects/video-004/renders/video-004-en.mp4 / -hi.mp4 | Reviewed renders (178.400 s each) | final |
| _fleet/local/handoffs/04-qa-reviewer-to-studio-coordinator.md | This handoff | final |

## Acceptance criteria
- [ ] Human reviewer has seen the verdict (READY), the 6 WARNs, and the metadata preview.
- [ ] Gate decision recorded (approval record with approver + timestamp + decision) keyed on run id `bibhuti-20261225T145020Z` if approved.
- [ ] No public upload before a valid approval record; private-first upload only if the gate approves.
- [ ] Ledger R4 + workflow state updated.

## Open questions
- Does the approval gate accept the Piper per-voice licence as a documented WARN, or require verified terms before monetised publish?
- Does the human reviewer accept the composite locked-pose keyframes as "live cartoon" quality, or request a follow-up with per-scene pose prompts / a character LoRA?
- Accept scene-008's starry-sky/tower artifact and scene-010's ~6 s character-less pan as-is, or request re-generation of those two scenes?
- Accept 178.4 s (-0.9%, 1.6 s below the 180 s band floor) as-is?
