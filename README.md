# kids-ai-studio

Local-first AI production studio for a bilingual (English + Hindi) kids' YouTube channel
(audience 2–6). This folder is the **project tree** from the execution plan (§7); the
**agent harness** that drives it was compiled to the parent folder's `.opencode/`.

## What's here

| Path | Purpose |
|------|---------|
| `core/` | orchestrator, workflow state, task queue, approval gate |
| `modules/` | one folder per production module (research → publishing) |
| `integrations/` | local tool adapters: llm, comfyui, tts, ffmpeg, youtube |
| `assets/` | characters, backgrounds, music, sound_effects, fonts |
| `templates/` | reusable templates per pillar: educational, rhymes, stories, shorts |
| `projects/video-001/` | per-video working dir (JSON contracts, images, audio, renders, metadata) |
| `exports/` | finished MP4s |
| `database/` | job/workflow state store (`jobs.json`) and metadata |
| `config/` | studio configuration (`studio.yaml`) |

## How the harness maps onto this tree

The compiled agents live in `../.opencode/agents/` and their skills in
`../.opencode/skills/`. Module folders here are the **output locations** those skills
write to; the plan's module names are kept as skill names:

| Module folder | Skill / agent |
|---------------|---------------|
| `modules/research` | `topic-research` (content-author) |
| `modules/script` | `script-writing` (content-author) |
| `modules/translation` | `hindi-adaptation` (content-author) |
| `modules/storyboard` | `storyboard-planning` (content-author) |
| `modules/character` | `character-continuity` (media-producer) |
| `modules/visual` | `visual-generation` (media-producer) |
| `modules/voice` | `voice-generation` (media-producer) |
| `modules/music` | `music-and-licensing` (media-producer) |
| `modules/video` | `video-assembly` (media-producer) |
| `modules/quality` | `quality-review` + `hindi-verification` (qa-reviewer) |
| `modules/publishing` | `publishing-prep` (studio-coordinator) |
| `core/workflow` | `studio-workflow` (studio-coordinator) |

## Run it

```
/studio-coordinator            # opencode: start the studio orchestrator
```

Run commands from **this directory** so relative paths (`database/jobs.json`,
`projects/`, `exports/`) resolve correctly. The job store path can be overridden with
`$STUDIO_JOB_STORE`.

## Hard rule

**No video is published public or scheduled without an explicit human approval record.**
Private-first uploads are allowed; the gate is enforced in code
(`skills/publishing-prep/scripts/publish.py`), not by convention. See plan §9.
