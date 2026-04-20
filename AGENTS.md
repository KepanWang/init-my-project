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

## Harness Workflow

- Start by reading `PROJECT.md`, `DECISIONS.md`, `TASKS.jsonl`, and `SESSION_SUMMARY.md` in the target project when they exist.
- Record durable project context in docs instead of relying on chat history.
- Keep task state current in `TASKS.jsonl` as work progresses.
- End each meaningful work session by updating `SESSION_SUMMARY.md` with what changed, what was verified, and what remains.
- When a new operating rule becomes durable project knowledge, capture it in `AGENTS.md` or `RUNBOOK.md`.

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
- Export templates into another directory: `./init-my-porject.sh /path/to/target`
- Force overwrite during export: `./init-my-porject.sh --force /path/to/target`

## File Map

- `init-files/AGENTS.md`: bootstrap agent operating rules for new projects.
- `init-files/PROJECT.md`: project context template.
- `init-files/DECISIONS.md`: design decision log template.
- `init-files/TASKS.jsonl`: task state machine log template.
- `init-files/SESSION_SUMMARY.md`: session handoff template.
- `init-files/RUNBOOK.md`: deployment and recovery template.
- `init-my-porject.sh`: exports the bootstrap files into a target directory.
