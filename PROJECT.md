# PROJECT.md

## Initialization Status

- Status: complete
- Last updated: 2026-04-29
- Initialized by: OpenCode

## Project Summary

- Name: init-my-project
- Purpose: Maintain reusable bootstrap files and an export script for initializing AI-assisted development projects.
- Primary users: Developers using OpenCode, Codex, or related AI coding tools who want exported scaffolding without rerunning `specify init`.
- Main outcomes: Generate safe, profile-specific project foundation files without overwriting user work by default.

## Scope

### In Scope

- Reusable project memory templates.
- Cross-agent workflow definitions.
- Thin tool-specific adapters.
- Profile and manifest based exports.
- Safe dry-run and non-destructive export behavior.

### Out Of Scope

- Generated feature specs in initial exports.
- Project-specific business assumptions in common templates.
- Automatic installation of external tools.
- Production deployment automation.

## Tech Stack

- Language/runtime: bash shell script plus static Markdown, JSON, and YAML templates.
- Frameworks: none.
- Database/storage: none.
- Package manager: none.
- External services: none required.

## Repository Structure

- `init-files/common/`: reusable project rules, memory templates, workflows, docs, and scripts.
- `init-files/common/docs/workflow/constitution-seed.md`: default input for `/speckit.constitution` in generated projects.
- `init-files/adapters/`: tool-specific wrappers plus vendored tool scaffolding.
- `init-files/manifests/`: script-friendly copy manifests.
- `init-files/profiles/`: human-readable profile descriptors.
- `init-my-project`: profile-aware export command.

## Common Commands

- Install: none.
- Run locally: `init-my-project --help`
- Test: `bash -n init-my-project && init-my-project /tmp/init-my-project-test opencode --local-source /Users/wonka/Documents/AI\ Workspace/Anima/init-my-project --dry-run --no-git-init`
- Lint: none configured.
- Format: none configured.
- Build: none.
- Validate all: `bash -n init-my-project && init-my-project /tmp/init-my-project-test opencode --local-source /Users/wonka/Documents/AI\ Workspace/Anima/init-my-project --dry-run --no-git-init`

## Constraints

- Preserve target project files unless `--force` is explicitly supplied.
- `init-my-project` requires a target path as the first positional argument; use `.` for the current directory.
- The second positional argument is the profile and defaults to `opencode`.
- Git initialization runs by default; Spec Kit scaffolding is exported from vendored profile templates.
- Keep common workflows tool-neutral.
- Do not include generated feature state in initial exports.
- Default template source is the internal Git repository `ssh://wonka@mac-hulk:222/wonka/init-my-project.git` on `main`.
- Use ASCII in templates unless a file already has a clear reason not to.

## Open Questions

- Whether to add a future `multi` profile for users who explicitly want multiple tool adapters in one export.
