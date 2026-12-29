# kids-ai-studio — Task Ledger

Single source of truth for fleet progress. The orchestrator updates this
after every phase; agents append rows for work they spawn.

**Run:** `bibhuti-20261225T145020Z` — video-004 (WonderTales World, **live cartoon** episode)
**Mode:** fresh run (user: "create a new story… I added new comfyUI so the cartoon generated looks real… create a live cartoon story, not just image and using them in video"). Prior video-003 run-state archived to `_fleet_prev/video-003-run/`.
**Scope:** bilingual EN+HI deliverable (channel default; no language override this run). **LIVE CARTOON:** every scene is a genuine LTX-Video I2V animated clip generated from a ComfyUI SDXL keyframe (real character motion), not a still image panned in a video. 16:9 standard, target ~180 s (band 180–300 s), 12–16 scenes. Cast ≤3 WonderTales characters. Stop at the approval package — produce + render + QA, present READY/BLOCKED at the human gate. No upload.
**Workflow state:** `idea` (gate closed).
**Creative direction:** WonderTales World stylized-3D cute cartoon (Style #5); original designs/composition only. New story — do not repeat video-003's "Zuzu and the Twinkling Star".

| # | Task | Owner | Depends on | Status | Artifact |
|---|------|-------|-----------|--------|----------|
| R0 | Phase 0 — context check, archive video-003 run-state, open run, seed ledger, write production order + Phase 1 handoff | studio-coordinator | - | done | `_fleet_prev/video-003-run/`; `projects/video-004/production-order.json`; `_fleet/local/handoffs/01-studio-coordinator-to-content-author.md` |
| R1 | Phase 1 — content authoring (ranked topic, EN master script, HI transcreation, live-I2V storyboard with motion contract) | content-author | R0 | done | `projects/video-004/{topic,script-en,script-hi,storyboard}.json`; `_fleet/local/handoffs/02-content-author-to-media-producer.md`; cast anchors added to `assets/characters/cast.json` (bobo 4301, ellie 4302) |
| R2 | Phase 2 — media production (ComfyUI SDXL keyframes, LTX-Video I2V live clips per scene, EN+HI narration, background rhyming song, render EN+HI) | media-producer | R1 | done | `projects/video-004/asset-manifest.json`; `projects/video-004/license-records.json`; `projects/video-004/renders/video-004-{en,hi}.mp4` (178.400 s each; −14.34/−14.41 LUFS; TP −1.28/−1.34 dBTP); 15/15 live_i2v clips; `_fleet/local/handoffs/03-media-producer-to-qa-reviewer.md` |
| R3 | Phase 3 — quality review (child safety, bilingual/Hindi verification, live-motion verification, AV, licensing) | qa-reviewer | R2 | done — verdict `pass-with-findings`, recommendation **READY** (25 PASS / 6 WARN / 0 FAIL) | `projects/video-004/qa-report.json`; `projects/video-004/metadata/{metadata.json,thumbnail.jpg}`; `_fleet/local/handoffs/04-qa-reviewer-to-studio-coordinator.md` |
| R4 | Phase 4 — human approval gate + publish | studio-coordinator | R3 | **awaiting-approval** (gate closed; stop-at-approval scope) | Approval package ready: `projects/video-004/metadata/metadata.json` + `thumbnail.jpg`; `projects/video-004/qa-report.json` (verdict pass-with-findings, 25 PASS / 6 WARN / 0 FAIL, recommendation READY); renders `projects/video-004/renders/video-004-{en,hi}.mp4`; `_fleet/local/handoffs/04-qa-reviewer-to-studio-coordinator.md` |

## Open items

- (R3 RESOLVED, qa-reviewer 2026-12-25) QA pass 1 complete: verdict `pass-with-findings`, recommendation **READY**, **0 FAIL / 6 WARN / 25 PASS** (31 checks, none skipped). Report `projects/video-004/qa-report.json`; package `projects/video-004/metadata/{metadata.json,thumbnail.jpg}`; handoff `_fleet/local/handoffs/04-qa-reviewer-to-studio-coordinator.md`. Every automated checker re-run by QA (check-rhyming-song exit 0, check-licenses exit 0, storyboard validator exit 0, loudnorm/ebur128, framemd5/diff live-motion, whisper ASR, SRT-vs-storyboard, metadata readback). Hindi-verification PASS.
- (R3 adjudicated → WARN, non-blocking) Programme 178.4 s = −0.9% vs 180 s target, 1.6 s below the 180 s band floor (15×12 s − 2×0.8 s xfade). Structurally caused + declared in storyboard; content complete; A/V both 178.4 s. Left to the gate as a WARN.
- (R3 adjudicated → PASS) Live-cartoon verified INDEPENDENTLY: 15/15 scenes 360/360 unique frames; frame-diff 11–76/255; best-global-shift residual ratio 0.88–1.00 (non-rigid character/env motion, NOT pan/zoom of a still); raw I2V 97f@16fps seeds 5001–5015, 0 retries; render.log uses 15 live `_scenes/*.mp4` clips, 0 keyframe stills; scene-013/007/015 inspected. Look-fidelity WARN: composite keyframes hold the locked portrait pose (all motion from I2V) — human reviewer to confirm "live cartoon" quality.
- (R3 new WARN, non-blocking) Generated-artifact visual deviations: scene-008 end ~3 s tilts to a starry deep-blue sky + distant tower silhouette; scene-010 pan_up leaves characters out of frame ~6 s (intended pan); scene-012 rainbow in background not Ellie's trunk; Bobo fur hue-remap (cream chest/paws); Ellie inner ears pink not mint-green; scene-009 spring → tall spout.
- (approval gate, carried WARN) Piper per-voice model licence terms (`en_US-lessac-medium`, `hi_IN-pratham-medium`) unverified offline — confirm before monetised publish. Also WARN: Apple system fonts (Arial Rounded Bold, Devanagari Sangam MN) bake burned captions, no license record; whisper base Hindi ASR emits Perso-Arabic (env limitation).
- (approval gate) Metadata policy: made_for_kids=true; contains_synthetic_media=false with recorded rationale (content_type=animation, stylised cartoon per repo policy); thumbnail 1280x720 present (qa-built from scene-001 keyframe) — confirm branding before upload.
- (carried) Creative brief absent on disk (not needed). bobo/ellie refs + cutouts resolved at R2.

## Accepted gaps (bounded, documented)

- (none yet)

Status values: pending / in-progress / done / blocked / dropped.
Never delete rows — mark them dropped with a reason.
