# AGENTS.md

This repository maintains the bootstrap files used when creating a new OpenCode project.

## Purpose

- Keep a reusable set of project initialization files under `init-files/`.
- Keep the root instructions in sync with the bootstrap `init-files/AGENTS.md` template.
- Provide a script that exports those bootstrap files into any target project directory.

## Working Rules

- Prefer small, direct changes over broad refactors.
- Update both `AGENTS.md` files together when changing agent rules.
- Treat `init-files/` as project templates, not as project-specific runtime state.
- Preserve user changes in target projects. Export scripts must not overwrite existing files unless explicitly forced.

## Template Architecture

- Treat `init-files/common/` as the source of reusable cross-agent project rules, workflows, memory templates, docs, and validation scripts.
- Treat `init-files/adapters/<tool>/` as thin tool-specific wrappers around common workflows.
- Do not duplicate full workflow logic across adapters. Update `common/workflows/` first, then adjust adapters only when the tool interface requires it.
- Vendored Spec Kit scaffolding for supported profiles may live under `init-files/adapters/<tool>/` when it is intentionally exported as static bootstrap content.
- Do not include `specs/<feature>/` directories in initial exports. Feature specs are created after a real requirement exists.

## Export Profiles

- Export behavior is controlled by explicit profiles and manifests such as `minimal`, `common`, `opencode`, `codex`, and full variants.
- A generated target project should only receive files relevant to the selected profile.
- Do not generate multi-agent tool files by default unless the selected profile explicitly requests them.
- Preserve target project files unless `--force` is explicitly supplied.
- Keep `--dry-run` support working so users can preview copies before modifying a target project.

## Workflow Source Of Truth

- Keep reusable process definitions in `init-files/common/workflows/`.
- Tool-specific command files under `init-files/adapters/` should invoke, reference, or summarize those workflows instead of redefining them independently.
- When workflow behavior changes, update the common workflow first and then update adapter wrappers as needed.

## Generated Project Boundaries

- Do not copy maintenance-only repository files into generated projects unless a profile explicitly includes them.
- Do not copy source conversation transcripts, local browser exports, or project-specific analysis notes into `init-files/`.
- Do not hard-code business-specific assumptions into common templates.

## Harness Workflow

- Start by reading `PROJECT.md`, `DECISIONS.md`, `TASKS.jsonl`, and `SESSION_SUMMARY.md` in the target project when they exist.
- Use `/office-hours` or `/discovery` to clarify new project context or vague requirements before formal specification.
- Record durable project context in docs instead of relying on chat history.
- Keep task state current in `TASKS.jsonl` as work progresses.
- End each meaningful work session by updating `SESSION_SUMMARY.md` with what changed, what was verified, and what remains.
- When a new operating rule becomes durable project knowledge, capture it in `AGENTS.md` or `RUNBOOK.md`.

## Session Closeout Workflow

- At the end of each meaningful work session, update `SESSION_SUMMARY.md`.
- Reflect task state changes in `TASKS.jsonl` before ending the session.
- Write durable design choices to `DECISIONS.md`.
- Write reusable operational knowledge to `RUNBOOK.md`.
- Only promote long-lived workflow constraints to `AGENTS.md`.
- Route cross-project learning candidates into the experience candidate layer instead of editing bootstrap templates automatically.

## Code Style

- Use portable shell where practical. This repository targets `bash` for the export script.
- Keep templates explicit and readable. Avoid clever generation logic when static files are enough.
- Use ASCII unless an existing file already uses another character set for a clear reason.

## Guardrails

- Do not store secrets, machine-local tokens, or environment-specific credentials in `init-files/`.
- Do not make the bootstrap script destructive by default.
- Do not add project-specific assumptions that would make the templates hard to reuse.
- Do not treat chat context as the only source of truth for ongoing work.

## Common Commands

- Preview repository state: `git status --short --branch`
- Review templates: `ls init-files`
- Preview export: `init-my-project /path/to/target opencode --dry-run --no-git-init`
- Export default OpenCode templates: `init-my-project /path/to/target`
- Export minimal templates: `init-my-project /path/to/target minimal`
- Force overwrite during export: `init-my-project /path/to/target opencode --force`

## File Map

- `init-files/common/AGENTS.md`: bootstrap agent operating rules for new projects.
- `init-files/common/PROJECT.md`: project context template.
- `init-files/common/DECISIONS.md`: design decision log template.
- `init-files/common/TASKS.jsonl`: task state machine log template.
- `init-files/common/SESSION_SUMMARY.md`: session handoff template.
- `init-files/common/RUNBOOK.md`: deployment and recovery template.
- `init-files/common/memory-bank/`: durable context, active state, lessons, and decision memory templates.
- `init-files/common/workflows/`: reusable workflow source of truth.
- `init-files/common/docs/workflow/`: workflow documentation exported to target projects.
- `init-files/adapters/opencode/`: OpenCode command wrappers around common workflows.
- `init-files/adapters/codex/`: Codex agent skills plus vendored Spec Kit scaffolding.
- `init-files/manifests/`: script-friendly source-to-destination copy lists.
- `init-files/profiles/`: human-friendly profile descriptors.
- `init-files/experience/`: candidate layer for cross-project experience extraction.
- `init-files/scripts/harvest-experience.py`: scheduled extraction framework for LM Studio.
- `init-files/prompts/experience-harvest-system.md`: system prompt used by the extraction script.
- `init-my-project`: exports a selected bootstrap profile into a target directory and is installed as a shell command via `~/.local/bin/init-my-project`.
