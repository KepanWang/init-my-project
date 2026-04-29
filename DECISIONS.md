# DECISIONS.md

Record durable repository decisions here.

## 2026-04-29: Use `init-my-project` as the installed command

- Status: accepted
- Context: The intended use is to run a simple command on multiple internal servers, often as `init-my-project .`.
- Decision: Rename the executable to `init-my-project`, install it via `~/.local/bin/init-my-project`, require the first positional argument as target path, default the second positional profile to `opencode`, and run Git and Spec Kit initialization by default.
- Rationale: This makes the command ergonomic for repeated server use while keeping opt-out flags for cases that should not initialize Git or Spec Kit.
- Alternatives considered: Keep shell extension and require `bash`, or keep all configuration as named flags.
- Consequences: Script help and docs should use `init-my-project <target> [profile] [options]`.
- Follow-up: After pushing, internal servers can install or update the command by linking or copying this executable from the checked-out repository.

## 2026-04-29: Prefer repository-backed bootstrap source

- Status: accepted
- Context: The bootstrap script needs to run on multiple internal servers, where relying on the script's current folder is fragile.
- Decision: Default `init-my-project` to clone `ssh://wonka@mac-hulk:222/wonka/init-my-project.git` at `main`, while retaining `--local-source` for development and tests.
- Rationale: A repository-backed source makes the script portable across internal servers and keeps each server aligned to the same template source.
- Alternatives considered: Require users to clone this repository manually on each server, or embed all templates into the script.
- Consequences: Servers running the script need Git and network access to the internal repository unless `--local-source` is supplied.
- Follow-up: Consider documenting a one-line bootstrap command after the script is committed and pushed.

## 2026-04-29: Make Git and Spec Kit initialization explicit flags

- Status: accepted
- Context: Some project bootstrap runs should initialize Git and Spec Kit immediately, but these operations should not be forced on every target project.
- Decision: Add `--git-init` and `--specify-init`, with `--specify-command` for environments where Spec Kit uses a different launcher.
- Rationale: Optional flags keep the default safe while supporting fully automated first-run setup.
- Alternatives considered: Always run both commands, or leave them as manual follow-up steps.
- Consequences: `--dry-run` now reports these actions without executing them, and real runs print command status output.
- Follow-up: Confirm the exact Spec Kit command used on internal servers.

## 2026-04-29: Use layered template architecture

- Status: accepted
- Context: The repository previously exported a flat `init-files/` directory, which made common workflows, tool adapters, and profile-specific exports hard to separate.
- Decision: Use `init-files/common/` as the source of reusable project rules and workflows, with `init-files/adapters/<tool>/` as thin wrappers and `init-files/manifests/` as export copy maps.
- Rationale: This keeps reusable behavior in one place while allowing OpenCode, Codex, and future adapters to stay small and profile-specific.
- Alternatives considered: Continue recursively copying all `init-files/`, or duplicate complete workflow instructions inside each tool adapter.
- Consequences: The export script must read manifests and map sources to target destinations. Template changes should start in `common/` before adapter updates.
- Follow-up: Consider adding a multi-tool profile only if users explicitly need one.
