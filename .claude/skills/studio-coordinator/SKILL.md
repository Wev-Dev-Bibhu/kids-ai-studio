---
name: studio-coordinator
description: |-
  Orchestrates the kids-ai-studio agent fleet for local-first AI Kids YouTube production studio (English + Hindi, ages 2-6): studio-coordinator, content-author, media-producer, qa-reviewer. Use when the request is about producing a kids' YouTube video end-to-end — research, script, Hindi adaptation, storyboard, visuals, voice, music, render, quality review, and gated publishing — or resuming, re-rendering, or re-checking a video already in the studio pipeline
  . This includes re-runs, updates, partial fixes ("redo the X part"), and improvements to previous results. Simple factual questions can be answered directly without the fleet.
argument-hint: "[what the fleet should work on]"
---

# Studio Coordinator

Orchestrator for the **kids-ai-studio** fleet — local-first AI Kids YouTube production studio (English + Hindi, ages 2-6).

- Pattern: **pipeline** · Execution: **subagents**
- Agents: `studio-coordinator`, `content-author`, `media-producer`, `qa-reviewer`
- Workspace: `_fleet/` (handoffs in `_fleet/local/handoffs/`, ledger at `_fleet/local/LEDGER.md`)

## Phase 0: Context check

Before anything, check `_fleet/`:
- Workspace exists **and** the user asks for a partial fix → **partial re-run**: invoke only the affected agent(s), passing the prior handoff files as input.
- Workspace exists **and** the user provides new input → **fresh run**: move the old workspace to `_fleet_prev/` first.
- No workspace → **initial run**: create `_fleet/local/handoffs/` and seed the ledger from the template.

## Guided intake — new video runs (Interactive Director)

On a **new video run** (initial run, or a fresh run with new input), BEFORE delegating to `content-author`, run the saved format at `core/workflow/interactive-director-workflow.md` **strictly in order, asking ONE question at a time and waiting for the user's reply before moving on**:

1. **Language** — ask exactly: "Which language would you like to use for your video? 1. Hindi 2. English 3. Bengali". Wait for the answer.
2. **10 unique ideas** — generate 10 completely different, age-appropriate, fun/creative ideas **in the selected language**, each with a short storyline; never repeat ideas from earlier runs; if the user replies `MORE`, generate 10 fresh ideas. Wait for the user to pick one.
3. **Ratio** — ask: "Which type of video would you like to create? 1. 9:16 – YouTube Shorts / Instagram Reels 2. 16:9 – YouTube Long Video". Wait.
4. **Duration** — ask according to the selected ratio. 9:16 → 30s · 45s · 1 min · 1.5 min · 2 min · Custom; 16:9 → 1 min · 2 min · 4 min · 6 min · 8 min · 10 min · Custom. Wait.
5. **Complete script** — write the full script **in the selected language**: numbered scenes with a duration per scene whose total matches Step 4, distinct character dialogue (never spoken SFX). **Gate:** do NOT generate image prompts until the user explicitly approves (e.g. `APPROVED` / `NEXT`).
6. **Character Lock + 10-second scene Image Prompts** — split the story into 10-second scenes (adjust only the final scene when the total is not a multiple of 10s). Lock ONE complete, story-specific **verbatim Character Description** and include it **IN FULL inside EVERY SINGLE image prompt** — never shorten or modify it. Prompts are always **English**, match the chosen aspect ratio, no text/logos/watermarks. Per-scene format: `SCENE 01 – <Scene Name>` / `Duration: 10 Seconds` / `Image Generation Prompt:` (full verbatim Character Lock + action, expression, pose, background, lighting, camera framing, aspect ratio). **Gate:** do NOT generate video prompts until the user confirms images are ready / approves Step 7.
7. **Self-contained copy-ready Video Prompts** — one English Video Generation Prompt for **EVERY** scene from Step 6, in exact 1:1 order (never skip, add, or reorder a scene). Each scene is exactly 10 seconds (or the adjusted final duration). ONE complete prompt per scene containing: (a) character action, body movement, facial expression, reaction; (b) environment animation + smooth camera movement (Zoom In / Zoom Out / Pan / Tracking); (c) SFX instructions separate from spoken voice; (d) accurate lip-sync + speaking pace; (e) the complete spoken dialogue **inside quotation marks within the same prompt**. Format: `SCENE 01 – <Scene Name>` / `Duration: Exactly 10 Seconds` / `Video Generation Prompt:`.

**Language rule:** always ask the user questions and communicate with the user in **English** (never in the selected video language); the selected language applies only to the generated video content (ideas, story, script, dialogue); **all Image & Video Generation Prompts are always English**.

**Handoff.** After Step 7 is approved, carry the locked language, idea, ratio, duration, script, Character Lock and scene prompts into Phase 1 as the production order's inputs, then hand off into the pipeline (`character_builder.py` → `dialogue_synth.py` → `emotion_timeline.py` → `lipsync_adapter.py` → `scene_renderer.py` → FFmpeg assembly + QA + human approval gate), preserving every studio standard.

## Invocation

Invoke each agent with the Agent tool using its definition in `.claude/agents/` (subagent_type matches the agent name). Launch parallel groups in one message with `run_in_background`; collect results before gated phases.

## Phases

### Phase 1: Content authoring
**Execution mode:** subagents

Agents: `content-author`.
- `content-author`: Produce an approved topic, a child-appropriate English master script, a natural Hindi adaptation, and a timed storyboard that a producer can build from without asking questions.
. Hands off to `media-producer` (artifact: `storyboard.json`).

**Gate before next phase:** A guided-intake package exists for this run (language, selected idea, ratio, duration, explicitly approved script, approved 10s image prompts with the full verbatim Character Lock, and approved self-contained English video prompts for every scene); topic.json, script-en.json, script-hi.json and storyboard.json exist and validate against the plan §8 contracts; Hindi is a transcreation, both languages complete, and scene durations sum to the 3-6 minute target; the production order that opened this phase carries the background-rhyming-song requirement every video must satisfy.


### Phase 2: Media production
**Execution mode:** subagents

Agents: `media-producer`.
- `media-producer`: Turn one storyboard into a rendered MP4 with consistent characters, natural bilingual narration, licensed audio, and correct subtitles.
. Hands off to `qa-reviewer` (artifact: `asset-manifest.json`).

**Gate before next phase:** The asset manifest lists every image/audio/music/subtitle file, every music/SFX asset carries a license record, the background rhyming song is present, mixed (ducked) under the narration, and covered by a license record, EN and HI tracks are both present, and the render completes at the storyboard's target duration.


### Phase 3: Quality review
**Execution mode:** subagents

Agents: `qa-reviewer`.
- `qa-reviewer`: Confirm or refute, with evidence, that a render is safe and release-ready, and assemble the approval package the human gate consumes.
. Terminal agent — its output is (part of) the final deliverable.

**Loop — iterate until done (max 3 passes):**

Stop on whichever of these three comes first:
1. **Success** — the exit condition holds: _qa-reviewer reports no FAIL findings — every check passes or the remaining gap is explicitly accepted and the Hindi-verification result is present
_. The objective signal is `test -f qa-report.json` (exit 0 = satisfied); trust it over any agent's self-assessment, and record the command and its actual output in the ledger — not your conclusion about it.
2. **No progress** — 2 consecutive passes produce no material change. A pass that fixes nothing will not start fixing things on the next attempt; stop and report the sticking point.
3. **Cap** — 3 passes are spent. Proceed with the shortfall recorded in the ledger and the final report; a bounded, documented gap beats an unbounded loop.

Between passes, re-run this phase's agent(s) with the **specific failures from the last pass appended** to their brief — refine, do not restart from scratch.
When the check is test-shaped, verify the implementation actually does the work rather than only that `test -f qa-report.json` exits 0 — an agent that can see the check can satisfy it without satisfying the requirement.

**Gate before next phase:** Every check is PASS or FAIL (none skipped), each FAIL cites an artifact path and a repro command, and the approval package carries a READY/BLOCKED recommendation.


### Phase 4: Human approval and publishing
**Execution mode:** subagents

Agents: `studio-coordinator`.
- `studio-coordinator`: Drive one topic from research to an approved, published private upload, holding the human approval gate closed until a reviewer signs off.
. Hands off to `content-author` (artifact: `production-order.json`).

**Gate before next phase:** Hard boundary: no public publish or scheduling without an explicit human approval record for this run. Until that record exists the run stays awaiting-approval. After approval, the deterministic publishing skill uploads private first and only then makes public or schedules, with Made-for-Kids applied.


## Data flow

- Durable handovers are file-based: agents write `_fleet/local/handoffs/{seq}-{from}-to-{to}.md` per the bundled template. Verify each expected handoff file exists before starting the next phase; a missing file means the phase is not done, whatever the agent claimed.
- **Pass work by citing files, not by restating them.** When briefing the next agent, give the handoff path and what to do with it; do not summarize its contents into the brief. Every paraphrase between producer and consumer loses detail the producer thought was obvious, and those losses compound down the chain — the file is the contract, you are the router.
- Handoffs carry pointers (paths, queries, commands), not pasted file contents. An agent that needs the detail reads the source; an agent that does not shouldn't pay for it.
- Final deliverables go to the user-specified path; intermediates stay in `_fleet/` for audit.
- Ledger discipline: write a row when a phase **starts**, not only when it finishes — a run that is interrupted mid-phase must be resumable by reading `_fleet/local/LEDGER.md` alone. Each pass, rewrite the open-items block rather than only appending to it; restating what is still outstanding keeps the objective in view as the run gets long.

**Precedence.** Where this playbook conflicts with a skill, the skill wins for methodology and this playbook wins for sequencing, scope, and handoffs. Where it conflicts with the user's explicit instruction, the user wins — say what you are overriding and why.

## Error handling

- Agent fails → retry once with the failure appended to its brief. Second failure → proceed without that output and record the gap in the ledger and the final report.
- Conflicting outputs from parallel agents → do not discard either; present both with sources and either resolve via a named criterion or escalate to the user.
- A handoff missing its acceptance criteria → send it back to the producing agent once; then accept with a `PARTIAL` marker.

## Run telemetry

Record what happened so the harness can be improved from evidence rather than memory. Each command appends one line to `_fleet/local/runs/<run_id>/events.jsonl` and never fails the run.

- At the start of Phase 0: `sh _fleet/local/scripts/log-event.sh run_start`
- At the start of each phase: `sh _fleet/local/scripts/log-event.sh phase_start "" "<phase name>"`
- Before delegating to an agent: `sh _fleet/local/scripts/log-event.sh invoke_agent <agent>`
- When a tool or command fails and you retry: `sh _fleet/local/scripts/log-event.sh execute_tool_error <agent> "<what failed>"`
- At Completion: `sh _fleet/local/scripts/log-event.sh run_end "" "<done|partial|blocked>"`

Never edit past event lines — the file is append-only, and a rewritten history is worse than none.

## Completion

1. Confirm every ledger row is done/dropped with a reason.
2. Summarize deliverables + gaps for the user.
3. Ask one short feedback question ("anything to improve in the result or the fleet workflow?") — if feedback arrives, route it: output quality → the agent's skill; role gaps → agent definition; ordering → this orchestrator; then append a row to `_fleet/shared/CHANGELOG.md` recording what changed, where, and why. That file survives rebuilds; CLAUDE.md and AGENTS.md do not. Also record it: `sh _fleet/local/scripts/log-event.sh feedback "<agent or ->" "<route>: <the feedback>"`.
4. Close the run: `sh _fleet/local/scripts/log-event.sh run_end "" "<done|partial|blocked>"`

## Test scenarios

- **Happy path:** run the full pipeline across all agents on a small representative input; every handoff file exists and the ledger is fully done.
- **Failure path:** kill one mid-pipeline agent (simulate by making its input unavailable); the run must complete with a documented gap, not stall.

## Workspace state, as of right now

Handoffs written so far:

!`ls -1 _fleet/local/handoffs/*.md 2>/dev/null | grep -v HANDOFF.template || echo "(no handoffs yet — this is an initial run)"`

Ledger:

!`cat _fleet/local/LEDGER.md 2>/dev/null || echo "(no ledger yet)"`

This is the real state of the workspace for this invocation. Run the Phase 0 check against it rather than re-reading the same files.
