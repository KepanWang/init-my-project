# SESSION_SUMMARY.md

## Last Updated

- 2026-04-29

## What Changed

- Installed the `office-hours` skill from `garrytan/gstack` into `~/.config/opencode/skills/office-hours`.
- Migrated bootstrap templates from flat `init-files/` into `init-files/common/`.
- Added memory-bank templates, reusable workflows, workflow docs, validation script placeholders, OpenCode command adapters, Codex skill adapters, profiles, and manifests.
- Reworked `init-my-project` into a profile-aware exporter with manifest-based `src` to `dest` mappings.
- Updated `init-my-project` to clone templates from the internal repository by default, with `--local-source` for development.
- Renamed the executable to `init-my-project` and installed it via `~/.local/bin/init-my-project`.
- Made target path the required first positional argument, profile the optional second positional argument defaulting to `opencode`, and Git/Spec Kit initialization default-on.
- Updated `init-my-project -h` to show the verified project build flow before parameter documentation, with each step annotated by purpose and output. Spec Kit commands are explicitly marked as external Spec Kit commands.
- Removed the standalone initialization interview step and folded its useful questions into `/discovery`.
- Deleted `INIT_QUESTIONNAIRE.md` from generated templates and manifests.
- Removed template-owned `spec-kit/` seed files from exports. Spec Kit-generated `.specify/` belongs to `specify init`, not this template repository.
- Added `/speckit.constitution` to the project-level initialization phase before `/office-hours` or `/discovery`.
- Added `docs/workflow/constitution-seed.md` as exported default input for `/speckit.constitution`.
- Reviewed and strengthened generated OpenCode command wrappers and Codex skill wrappers so each command states inputs, actions, and expected outputs instead of only pointing at workflow files.
- Replaced empty `-` placeholders in generated context templates with explicit guidance for how the field should be filled.
- Reworked generated `scripts/validate.sh` and `scripts/test.sh` so they perform useful bootstrap validation and test-runner detection instead of printing inert placeholder messages.
- Compressed high-frequency generated files: `AGENTS.md` is now under 1500 bytes, `workflows/autopilot.md` is 814 bytes, and `docs/workflow/constitution-seed.md` is 1262 bytes in opencode export.
- Localized core templates and workflows into concise Chinese while preserving command names, file names, paths, and workflow step names.
- Synced the new compact `AGENTS.md` source-priority model with `docs/workflow/source-of-truth.md` and `workflows/autopilot.md`.
- Kept `workflows/lessons.md` available for on-demand use, but intentionally left it out of high-frequency `AGENTS.md`.
- Added `workflows/plan-prep.md` plus OpenCode `/plan-prep` and Codex `plan-prep` adapters.
- Inserted `/plan-prep` between `/speckit.clarify` and `/speckit.plan` in the help flow, manifests, and validation checks.
- Updated root `AGENTS.md` with architecture, export profile, workflow source-of-truth, and generated-project boundary rules.

## Verification

- Passing: `bash -n init-my-project`
- Passing: `init-my-project /tmp/init-my-project-minimal-test minimal --dry-run --no-git-init --no-specify-init`
- Passing: `init-my-project /tmp/init-my-project-opencode-test opencode --dry-run --no-git-init --no-specify-init`
- Passing: `init-my-project /tmp/init-my-project-e2e codex-full --local-source /Users/wonka/Documents/AI\ Workspace/Anima/init-my-project --no-git-init --no-specify-init`
- Passing: `init-my-project /tmp/init-my-project-remote-mode-dry-run opencode-full --local-source /Users/wonka/Documents/AI\ Workspace/Anima/init-my-project --dry-run --specify-command true`
- Passing: `init-my-project /tmp/init-my-project-git-specify-test minimal --local-source /Users/wonka/Documents/AI\ Workspace/Anima/init-my-project --git-init --specify-init --specify-command "true"`
- Passing: `init-my-project --help`
- Passing: `init-my-project /tmp/init-my-project-new-cli-default --local-source . --dry-run --specify-command true`
- Passing: `init-my-project /tmp/init-my-project-new-cli-real minimal --local-source . --no-specify-init`
- Passing: `init-my-project . opencode --local-source /Users/wonka/Documents/AI\ Workspace/Anima/init-my-project --dry-run --no-git-init --no-specify-init`
- Passing: `bash -n init-my-project && init-my-project -h`
- Passing: `init-my-project /tmp/init-check-opencode opencode --local-source /Users/wonka/Documents/AI\ Workspace/Anima/init-my-project --no-git-init --no-specify-init && /tmp/init-check-opencode/scripts/validate.sh`
- Passing: `init-my-project /tmp/init-check-codex codex --local-source /Users/wonka/Documents/AI\ Workspace/Anima/init-my-project --no-git-init --no-specify-init && /tmp/init-check-codex/scripts/validate.sh`
- Passing: generated opencode/codex templates contain no `INIT_QUESTIONNAIRE`, empty standalone `-` placeholders, or old inert validation/test placeholder messages.
- Passing: generated opencode critical sizes: `AGENTS.md` 1494 bytes, `docs/workflow/constitution-seed.md` 1262 bytes, `workflows/autopilot.md` 814 bytes.
- Passing: final opencode/codex export validation after source-priority sync. Current key sizes: `AGENTS.md` 1550 bytes, `workflows/autopilot.md` 1040 bytes, `docs/workflow/source-of-truth.md` 819 bytes.
- Passing: `plan-prep` integration validation for `opencode` and `codex` exports, including generated workflow/adapter files and `init-my-project -h` flow output.
- Failing: none known.
- Not run: full export for every profile into separate directories.

## Current State

- The repository now represents a general project foundation generator instead of a flat OpenCode-only bootstrap.
- The old misspelled executable is replaced by installed command `init-my-project`.

## Open Questions

- Whether to add a future explicit multi-tool profile.

## Next Steps

- Review generated file content and commit when ready.

## Files To Read First Next Session

- `AGENTS.md`
- `PROJECT.md`
- `DECISIONS.md`
- `TASKS.jsonl`
- `SESSION_SUMMARY.md`
