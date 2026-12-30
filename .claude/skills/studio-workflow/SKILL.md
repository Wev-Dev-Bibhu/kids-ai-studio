---
name: studio-workflow
description: |
  Workflow-state and task-queue methodology for the studio orchestrator — opening runs, tracking stage state, idempotent retries, and holding the human approval gate closed until an explicit approval record exists. Use when driving a video through the pipeline, when resuming an interrupted run, when a stage must be retried without duplicating work, or when deciding whether publish is allowed.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/state.py *)
x-fleetsmith-origin: human
---

Orchestration skill for the **studio-coordinator** (orchestrator). It carries the
workflow state (plan §7 `core/*`), the task queue, idempotent retries, and the
hard human approval gate between QA and publishing — a stopping condition, never
an optional step. Scope note: serves studio-coordinator only; it makes no content
decisions, it only dispatches and records state.

**With this skill vs without:** a without-skill run re-drives the whole pipeline on
every resume and can double-upload; a with-skill run resumes from the last completed
stage, retries idempotently, and physically cannot publish without an approval record —
the run stays `awaiting-approval` until a human signs off.

## 0. Guided intake (new video runs)

A **new video run** opens with the interactive director intake in
`core/workflow/interactive-director-workflow.md` — run it strictly in order, ONE
question at a time, waiting for each reply: (1) language, (2) 10 unique in-language
ideas (`MORE` → 10 fresh), (3) ratio, (4) duration, (5) full script + explicit
approval gate, (6) 10-second scene image prompts in English each repeating the full
verbatim Character Lock + confirmation gate, (7) one self-contained copy-ready
English video prompt per scene with quoted dialogue inside. The orchestrator always
asks the user questions in English; the selected language applies only to the
generated video content (ideas, story, script, dialogue); image/video generation
prompts are always English. Record the locked choices in the run record before Phase 1.

## 1. Job record (plan §8)

Every job gets a **unique id**, `status`, `input_paths`, `output_paths`,
`model/tool_version`, `timestamps`, `error`, and `retry_count`. Persist in the
workflow store (plan §5: SQLite). One job record per video run.

## 2. State machine

Advance only forward through the plan §8 statuses:
`idea → scripted → storyboarded → assets_ready → rendered → qa_pending → approved →
uploaded → scheduled/published`. A stage moves forward only when its output artifact
exists and validates. Drive it with the bundled script:

`python3 scripts/state.py open <run_id>` · `set <run_id> <status>` · `status <run_id>`

## 3. Idempotent retries

A retry is keyed by (stage, input hash). Never re-run a stage whose output already
exists and validates — re-running wastes local compute and risks divergence; never
re-upload — the upload step records its `videoId` and short-circuits. On failure retry
once, record the error, then surface the blocker with the failing artifact path.

## 4. The approval gate (hard stop)

The run sits at `qa_pending` until QA returns a READY/BLOCKED report. Even READY does
**not** authorise publishing: record a separate **approval record** (`run_id`,
`approver`, `timestamp`, `decision`) and only then move to `approved`. Absent or
ambiguous approval → stay `awaiting-approval`, do not publish (plan §9).

## 5. Wrapping the pre-existing agent (ASSUMED: opaque)

The plan's custom agent is the entry point; treat its internals as **opaque** — do not
depend on its job-execution model or tool interface. Drive it through files (run
records, artifacts) and this state store, so the harness is portable whatever that
agent exposes. Read `references/state-machine.md` for the transition table, the
approval-record shape, and the retry/idempotency keying rules.
