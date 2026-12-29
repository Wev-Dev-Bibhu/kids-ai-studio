---
name: quality-review
description: |
  Adversarial quality battery for a rendered kids' video — child-safety, bilingual QA, AV/subtitle verification, licensing, and metadata policy — producing qa-report.json and the approval package. Use when it is the gate before the human approval step — when asked to check whether a video is release-ready, when a render is suspected of desync, clipping, or a policy problem, or when deciding READY vs BLOCKED.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/verify.sh *)
x-fleetsmith-origin: human
---

Verification skill for the **qa-reviewer** agent (work type #10). It runs the
automated checks (loudness, subtitle timing, ASR-vs-script via Whisper.cpp) plus
the LLM judgments (child-safety, visual continuity, licensing, metadata/Made-for-Kids)
and produces `qa-report.json` with a READY/BLOCKED recommendation and the approval
package. Scope note: serves qa-reviewer only; it is the independent context that
must not be shared with the authors.

**With this skill vs without:** a without-skill run eyeballs the video and says "looks
fine"; a with-skill run executes every automated check every time and returns
PASS/FAIL per check with a repro command for each FAIL — so a desync, a clipping
spike, or a narration/script divergence cannot hide behind a pleasant impression.

## 0. Rules of engagement

- Verification never shares the authors' context; judge the artifacts, not the intent.
- Run every check, every time; report PASS/FAIL, never skip. A check that cannot run
  is **FAIL (unverified)**, never PASS.
- You verify, producers fix: report defects with evidence; never edit the artifacts
  (a verifier that edits erases the defect from the record).
- Plausible-but-uncertain → **WARN** with both readings, kept auditable.

## 1. Automated checks (call the scripts — do not re-derive)

`bash scripts/verify.sh <render.mp4> script-en.json subtitles/en.srt subtitles/hi.srt`
runs: loudness (`ffmpeg ebur128`/`loudnorm`: flag clipping, target −14 LUFS, true
peak), subtitle timing/drift (SRT vs audio duration and speech onsets via
`ffprobe`/`silencedetect`), and **ASR-vs-script** — transcribe with Whisper.cpp
(`whisper-cli -oj`) and diff against the script to catch narration that diverges or is
mispronounced. Each check prints PASS/FAIL + the repro command.

## 2. LLM judgments (you adjudicate)

- **Child-safety** (plan §9): no dangerous imitation, bullying, fear, or harmful
  behaviour; the moral's consequence matches the moral (safety inversion).
- **Visual continuity**: characters on-model vs the bible; no off-palette or
  inappropriate frames.
- **Licensing**: every music/SFX/voice/font asset has a license record
  (`license-records.json`); flag any asset without documented rights.
- **Metadata / Made-for-Kids**: title/description/thumbnail accurate and not
  misleading; the correct Made-for-Kids audience setting is applied.
- **Language parity**: every scene has EN and HI narration; both tracks complete.

## 3. Hindi

Delegate the Hindi-specific judgment to the `hindi-verification` skill and include its
result verbatim in this report (register, pronunciation, gendered forms, rhyme,
Devanagari).

## 4. Output — `qa-report.json` + approval package

`qa-report.json`: `run_id`, `checks[]` (`{name, verdict, evidence_path,
repro_command?, note?}`), `hindi_verification`, `recommendation` (READY/BLOCKED),
`summary`. Assemble the approval package (render + report + metadata preview) and hand
it back; the human gate consumes it. Read `references/qa-checks.md` for thresholds and
`references/qa-report-schema.md` for the report shape.
