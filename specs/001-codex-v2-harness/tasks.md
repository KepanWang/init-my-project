# Tasks: Codex V2 Harness Scaffold

- [ ] T001 Add `--v2` parsing and manifest routing to `init-my-project`, including validation that `--v2` only works with `codex` and `codex-full`.
- [ ] T002 Create V2 manifests and profile metadata for `codex-v2` and `codex-full-v2`.
- [ ] T003 Build `init-files/common-v2/` with `.my-project/` layout, relocated durable files, relocated scripts, raw index skeleton, review feedback intake, and path registry.
- [ ] T004 Implement V2 Harness script updates for new paths, expanded state fields, analyze gate, review feedback status, promotion staging, and closeout blocking.
- [ ] T005 Implement the `tasks.md -> TASKS.jsonl` derived working-set contract, including sync metadata, freshness checks, and anti-drift behavior.
- [ ] T006 Build `init-files/adapters/codex-v2/` with updated `.specify` harness hooks and commands that point to `.my-project/scripts/harness.py`.
- [ ] T007 Replace V1-style Codex exported docs with V2 orchestrator/subagent docs and update `autopilot`, `discovery`, `review-qa`, `memory-update`, `experience-capture`, and `session-handoff` skills.
- [ ] T008 Update root repository metadata and maps where needed so the repo documents the new V2 source trees and manifests without misrepresenting V1.
- [ ] T009 Verify V1 remains unchanged and V2 exports correctly via dry-run and a real temp export, then run governance-oriented validation on the exported V2 project.
