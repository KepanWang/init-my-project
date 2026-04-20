# AGENTS.md

This file defines how agents should work in this project.

## Project Rules

- Read the current code and docs before changing behavior.
- Prefer the smallest correct change.
- Keep implementation aligned with the current project structure and naming.
- Update docs when behavior, workflows, or operating assumptions change.

## Harness Workflow

- Start each session by reading `PROJECT.md`, `DECISIONS.md`, `TASKS.jsonl`, and `SESSION_SUMMARY.md`.
- Use those files as the durable project memory instead of relying on prior chat alone.
- Update `TASKS.jsonl` as task status changes.
- After finishing a meaningful unit of work, update `SESSION_SUMMARY.md` with changes, verification, and next steps.
- When a decision becomes durable, record it in `DECISIONS.md`.
- When an operational step becomes durable, record it in `RUNBOOK.md`.

## Code Style

- Match the established style of the repository.
- Favor straightforward code over indirection.
- Add comments only when they explain non-obvious reasoning.
- Avoid speculative abstractions and compatibility layers unless there is a concrete need.

## Guardrails

- Never commit secrets, credentials, or local-only configuration.
- Never use destructive commands by default.
- Do not overwrite user-authored files during automation unless explicitly requested.
- Do not change deployment, data, or migration behavior without documenting it in `DECISIONS.md` or `RUNBOOK.md` when relevant.
- Do not rely on ephemeral chat history as the only project memory.

## Source Of Truth

- `PROJECT.md`: current goals, environment, dependencies, and entry points.
- `DECISIONS.md`: important technical decisions and their rationale.
- `TASKS.jsonl`: machine-readable task state.
- `SESSION_SUMMARY.md`: end-of-session summary for the next agent.
- `RUNBOOK.md`: operational procedures for deploy, recovery, and debugging.

## Common Commands

- Install dependencies: document the real command in `PROJECT.md`
- Run tests: document the real command in `PROJECT.md`
- Run the app locally: document the real command in `PROJECT.md`
- Lint or format: document the real command in `PROJECT.md`

If the exact commands are not known yet, fill them in before relying on automation.
