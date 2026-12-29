# kids-ai-studio — agent harness

**Goal:** local-first AI Kids YouTube production studio (English + Hindi, ages 2-6)

For producing a kids' YouTube video end-to-end — research, script, Hindi adaptation, storyboard, visuals, voice, music, render, quality review, and gated publishing — or resuming, re-rendering, or re-checking a video already in the studio pipeline
, run the fleet orchestrator instead of working solo. Simple questions can be answered directly.

## Invoking the fleet

- **opencode:** run `/studio-coordinator`, or switch to the `studio-coordinator` primary agent (fleet subagents live in `.opencode/agents/`).
- **goose:** `goose run --recipe .goose/recipes/studio-coordinator.yaml`
- **Claude Code:** the `studio-coordinator` skill triggers on domain requests (see CLAUDE.md).

## Coordination

Fleet coordination is file-based under `_fleet/`: handoff documents in `_fleet/local/handoffs/` (template provided) and a task ledger at `_fleet/local/LEDGER.md`. Handoff files are the source of truth between agents — read them before resuming or auditing fleet work, and never delete them mid-run.

## Changelog

Harness changes are recorded in `_fleet/shared/CHANGELOG.md` — append a row there rather than editing this file, which is regenerated on every build.
