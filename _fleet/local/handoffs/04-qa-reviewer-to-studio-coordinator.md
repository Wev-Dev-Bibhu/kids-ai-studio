# Handoff: qa-reviewer -> studio-coordinator

- **Task:** Re-run Phase 3 QA (R6, partial re-run `bibhuti-20261229T134843Z`) of **video-005** (Hindi-only, realistic Blender 3D, **v2-realism** re-render pass) — complete; approval package v2 assembled; recommendation **READY** for the human approval gate (stop-at-approval, nothing uploaded).
- **Status:** ready
- **Pass:** **2 (v2-realism)** — supersedes pass-1 report; content/audio unchanged, all 15 shots re-rendered with `config/render_realism.json` v1.0 (`pixar_junior_realism_m5_16gb`) and the render re-assembled.

## Objective
Present the assembled approval package v2 (`projects/video-005/qa-report.json` + `projects/video-005/metadata/{metadata.json,thumbnail.jpg}` + `projects/video-005/renders/video-005-hi.mp4`) at the **human approval gate** (R7) for run `bibhuti-20261229T134843Z`; record the human decision and keep the gate closed until an explicit approval record exists. Do NOT upload.

## Output format
- `projects/video-005/qa-report.json` — **40 checks: 34 PASS / 6 WARN / 0 FAIL**, verdict `pass-with-findings`, recommendation `READY`. Includes `hindi_verification`, `deviations_adjudicated` (D1–D12), `open_for_human_gate`, `review_package`, `render_pass: v2-realism`.
- `projects/video-005/metadata/metadata.json` — Hindi-only metadata unchanged in policy: `made_for_kids=true`, `contains_synthetic_media=false` (explicit GenAI decision), `defaultLanguage=hi`, `categoryId=27`, `localizations.hi.title`, `description_hi`, `run_id`; `qa_note` + `thumbnail_status` + `open_warnings` updated for v2-realism (D10–D12).
- `projects/video-005/metadata/thumbnail.jpg` — 1280x720 JPEG **regenerated from the v2-realism render** (t=8.5 s, scene-001) + Devanagari title/subtitle via CoreText (shaping verified).
- This handoff; ledger R6 -> done.

## Sources and tools
- Report: `projects/video-005/qa-report.json` (per-check `verdict`, `evidence_path`, `repro_command`, `notes`).
- Render: `projects/video-005/renders/video-005-hi.mp4`; clips `projects/video-005/clips/scene-001..015.{mp4,qa.json}`.
- Handoff contract: `_fleet/local/handoffs/03-media-producer-to-qa-reviewer.md` (RE-RUN section + acceptance criteria).
- Evidence scratch (not deliverables): `/private/var/folders/fb/h8n29yln2454jqztfn7f7k9w0000gn/T/opencode/v5qa2/` (motion.py, motion.json, midpoints.png, joins.png, compare_pass1_vs_pass2.png, cands.png, thumb-base.png, title-overlay.png).

## Boundaries
- QA reviewed only; did NOT edit media, re-render, upload, or alter the approval gate.
- Only QA-owned `projects/video-005/metadata/` was updated (thumbnail stale -> regenerated from v2 render; metadata text refreshed).
- Bundled `validate-storyboard.py` intentionally NOT run (requires narration.en; HI-only override). Used `validate_storyboard_hi.py` -> exit 0.

## Context digest
- **Scope:** Hindi-only (user override; narration.en waived, not a defect). Realistic Blender 5.3.1 EEVEE 3D, one lead per shot (tunnu tiger / diya bunny), 15 scenes x 13.0 s, 4x0.4 s xfade = 193.417 s, 1280x720 24 fps h264 yuv420p + AAC 48k stereo, 4642 frames.
- **Verdict:** **READY** — ZERO FAIL. **34 PASS / 6 WARN / 0 FAIL** (40 checks; +4 new v2-realism checks).
- **v2-realism verified (every clip's `.qa.json`):** 16-key `realism_checks` block on 15/15. True on ALL 15: procedural_noise, normal_maps, roughness_map, ambient_occlusion, soft_shadows, subsurface_scattering, motion_blur, color_grade, detailed_geometry, pbr_textures, emissive_bloom; `particles=28`, `grass_tufts=70`, `hdri_sky='procedural_hdri_multiple_scattering'` (truthy). `planar_reflection` true on the 5 water scenes (001,002,013,014,015) and false on the 10 sunny_hill/magic_forest scenes (no water plane; manifest `realism_planar_reflection_applicable` matches env) — **D11 adjudicated ACCEPT, not a defect**. `burn_subtitles=false` x15; `decision=pass`, `frames=312` x15. Manifest: `render_pass='v2-realism'`, `realism_framework` v1.0 / 14 rules == config, per-scene `realism_all_applicable_true=true` x15. **D12 ACCEPT** (Blender 5.3.1 renames Nishita sky to MULTIPLE_SCATTERING). **D10 ACCEPT.**
- **Visual realism improvement (independent):** side-by-side pass1-vs-pass2 (frame 150, scenes 001/006/010/013) shows v2 has SSS skin shading, glossy reflective eyes, soft area-light shadows, firefly/pollen particles, grass tufts, pebbles, deeper hazy depth; pass-1 was flat matte with sparse ground detail. Still stylised "Pixar-junior" 3D, not photoreal (D5/D10 WARN — human gate to confirm).
- **3D-motion crux re-verified on the 15 NEW clips:** 312/312 unique frames x15; frame-diff mean 0.58–3.10, median 0.62–3.06, 310–311/311 transitions non-zero; best-global-shift residual/raw = 1.000 on all sampled transitions (non-rigid local motion, NOT pan/still); assemble log video inputs = 15 clips (0 stills); render-summary 15/15 `attempt=1`, `failed=[]`, 2474.9 s; clip mtimes 19:29–20:01, assemble 20:01:49.
- **AV unchanged + re-measured:** 193.416667 s (4642 frames), 1280x720 24 fps h264 yuv420p + AAC 48 kHz stereo; loudness -13.9 LUFS, LRA 2.6, TP -2.4 dBFS, flat factor 0; silencedetect -45 dB d=1.5 -> 0 events; fade-in 0→70→169 luma (0–0.6 s), fade-out 93→15 (end); 15 narration wavs 13.000 s non-silent (RMS -15.6..-16.9, peak -2.0..-3.4); spoken ≤12.267 s ≤ 12.35 budget; visemes 90–117/scene (acoustic_fallback).
- **Subtitles:** sidecar only, 15 cues, text == script-hi == storyboard narration == hi.srt verbatim (15/15), 0 overlaps, last end 193.2 s; NO burned captions (15 midpoints inspected); 4 xfade joins clean (dissolve frames inspected).
- **Background rhyming song:** check-rhyming-song PASS (2 beds), check-licenses OK (4 assets); present in FINAL mix (corr 0.06–0.20, ls_gain 1.15–1.43); bed ducked -39.0, gentle -34.1/-34.5, chorus -30.4/-30.7, back under -38.6 vs voice ~-16 dBFS.
- **Hindi:** register तुम (आप=0, तुम=3), gender dominant correct, Devanagari clean (0 Latin/digits), chorus identical s012==s014, 3-way parity 15/15, no spoken onomatopoeia; ASR WARN (whisper ggml-base Perso-Arabic/Latin — env limitation).
- **Child safety:** PASS — content unchanged; no fear/violence/dangerous imitation; moral consequence matches moral; pond scene safe.
- **Metadata/policy:** made_for_kids=true; contains_synthetic_media=false (explicit rationale, stylised 3D animation); defaultLanguage hi; categoryId 27; localizations.hi.title; thumbnail regenerated from v2 render.
- **Finding fixed (QA-owned metadata):** pass-1 `metadata/thumbnail.jpg` (mtime 18:48) showed the old pre-realism frame; regenerated from v2 render t=8.5 s — shaping verified (टुन्नू conjunct, गूँज chandrabindu), 1280x720 mjpeg.
- **6 non-blocking WARNs:** asr-vs-script-hi (Perso-Arabic); hindi-gender-nuance (पहाड़ी बोले x2 chorus, पहाड़ी ने फिर कहा); lipsync-acoustic-fallback; kokoro-licence-unverified (D4); visual-fidelity-deviations (D1/D2/D5/D7/D9/D10/D11/D12); thumbnail system-font rendering.

## Failed approaches
- Naive boolean check flagged `hdri_sky`/`particles`/`grass_tufts` as non-true because they carry string/count values (`procedural_hdri_multiple_scattering`, 28, 70) — they are the framework's truthy success encodings (D12); adjudicated by value, not `is True`.
- System python3 has no numpy -> used `.venv/bin/python3` for motion/bed analysis; PIL no `raqm` -> CoreText via `swift` for Devanagari thumbnail title.
- Bundled `validate-storyboard.py` requires narration.en -> used `validate_storyboard_hi.py`.

## Artifacts
| Path | What it is | State |
|------|-----------|-------|
| `projects/video-005/qa-report.json` | QA verdict pass 2: 34 PASS / 6 WARN / 0 FAIL, READY, v2-realism checks + hindi_verification + D1–D12 adjudicated | final |
| `projects/video-005/metadata/metadata.json` | Hindi-only metadata + policy/GenAI decision + v2-realism notes | final |
| `projects/video-005/metadata/thumbnail.jpg` | 1280x720 thumbnail from v2-realism frame (t=8.5 s), Devanagari shaped via CoreText | final |
| `projects/video-005/renders/video-005-hi.mp4` | v2-realism final Hindi render (reviewed, unmodified; 193.417 s, -13.9 LUFS) | final |
| `projects/video-005/clips/scene-001..015.{mp4,qa.json}` | 15 re-rendered shots + realism_checks QA (reviewed, unmodified) | final |
| `_fleet/local/handoffs/04-qa-reviewer-to-studio-coordinator.md` | this handoff | final |

## Acceptance criteria
- [x] `qa-report.json` verdict + per-check evidence; D1–D12 adjudicated; 0 FAIL.
- [x] v2-realism: all 15 `.qa.json` carry `realism_checks` (all applicable true, `burn_subtitles:false`); planar N/A accepted (D11); hdri naming accepted (D12); D10 accepted; visual improvement verified vs pass 1.
- [x] Independent verify: 193.417 s, 1280x720 24 fps h264 yuv420p + AAC 48 kHz stereo, -13.9 LUFS, TP -2.4 dBFS, no clipping, no dead air.
- [x] Independent verify: 15 NEW Blender 3D clips (312 frames, QA pass, unique frames, frame-diff motion, non-rigid residual 1.000), 0 stills, render-summary 15/15 attempt=1.
- [x] Independent verify: 15 narration wavs non-silent, visemes present; Hindi register/gender/Devanagari/chorus/parity.
- [x] Independent verify: rhyming-song bed present+ducked+lifted+licensed in final mix; check-licenses + check-rhyming-song pass.
- [x] Independent verify: no burned subtitles; hi.srt 15 cues verbatim; joins clean.
- [x] `metadata/` refreshed (thumbnail from v2 render, metadata notes); ledger R6 done; nothing uploaded; gate closed.

## Open questions
- Accept the v2-realism "Pixar-junior" stylised-realistic look (D5/D10) as the realistic-3D deliverable? (visibly more realistic than pass 1; still not photoreal)
- Accept D11 (planar_reflection N/A on the 10 dry sunny_hill/magic_forest scenes) and D12 (hdri_sky reported as `procedural_hdri_multiple_scattering`)?
- Accept D1 (echo light-ripple FX omitted; SFX + reactions carry it)?
- Accept D4 (Kokoro-82M licence terms unverified offline; confirm before monetised publish)?
- Confirm Hindi poetic/colloquial पहाड़ी gender nuances (पहाड़ी बोले chorus; पहाड़ी ने फिर कहा) acceptable?
- Accept duration 193.4 s (inside 180-300 band; -0.8% vs 195.0 target from 4 xfades) and scene-002 speed 1.04?
