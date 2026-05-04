# DECISIONS.md

Record durable repository decisions here.

## 2026-04-29: Use `init-my-project` as the installed command

- Status: accepted
- Context: The intended use is to run a simple command on multiple internal servers, often as `init-my-project .`.
- Decision: Rename the executable to `init-my-project`, install it via `~/.local/bin/init-my-project`, require the first positional argument as target path, default the second positional profile to `opencode`, and run Git initialization by default.
- Rationale: This makes the command ergonomic for repeated server use while keeping Git optional and exporting tool scaffolding directly from the template repository.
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

## 2026-04-29: Export vendored Spec Kit scaffolding instead of running `specify init`

- Status: accepted
- Context: For the supported `opencode` and `codex` profiles, `specify init` only installs deterministic scaffold files, so rerunning it during every export is unnecessary and slows bootstrap.
- Decision: Vendor the generated `.specify` and tool-integration scaffolding under `init-files/adapters/`, remove `--specify-init` and `--specify-command` from `init-my-project`, and export those files directly.
- Rationale: Direct file export is faster, deterministic, offline-friendly, and keeps supported profile outputs aligned with a known tested structure.
- Alternatives considered: Keep runtime `specify init`, or vendor only `.specify` while reconstructing integration files manually.
- Consequences: Supported integrations must be refreshed in this repository when Spec Kit changes, and `codex` now exports `.agents/skills` instead of the old `.codex` placeholder layout.
- Follow-up: Refresh vendored `opencode` and `codex` scaffolds whenever upgrading the supported Spec Kit version.

## 2026-04-29: Use layered template architecture

- Status: accepted
- Context: The repository previously exported a flat `init-files/` directory, which made common workflows, tool adapters, and profile-specific exports hard to separate.
- Decision: Use `init-files/common/` as the source of reusable project rules and workflows, with `init-files/adapters/<tool>/` as thin wrappers and `init-files/manifests/` as export copy maps.
- Rationale: This keeps reusable behavior in one place while allowing OpenCode, Codex, and future adapters to stay small and profile-specific.
- Alternatives considered: Continue recursively copying all `init-files/`, or duplicate complete workflow instructions inside each tool adapter.
- Consequences: The export script must read manifests and map sources to target destinations. Template changes should start in `common/` before adapter updates.
- Follow-up: Consider adding a multi-tool profile only if users explicitly need one.
