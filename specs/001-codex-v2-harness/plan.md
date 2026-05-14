# Implementation Plan: Codex V2 Harness Scaffold

## Summary

实现新增的 V2 Codex 专属脚手架，同时保留现有 V1。  
策略是引入独立的 V2 manifests、V2 common scaffold、V2 codex adapter 和 V2 harness implementation，避免在现有 V1 文件上做破坏性改造。

## Architecture Decisions

### 1. V2 uses parallel source trees

- Add `init-files/common-v2/`
- Add `init-files/adapters/codex-v2/`
- Add `init-files/manifests/codex-v2.json`
- Add `init-files/manifests/codex-full-v2.json`

Reason:

- Preserve V1 behavior
- Make `.my-project/` layout and new Harness rules explicit
- Avoid mixing V1/V2 path logic into the same template files

### 2. CLI keeps user-facing profile names

- User still invokes:
  - `codex --v2`
  - `codex-full --v2`
- `init-my-project` maps those to internal manifests:
  - `codex-v2`
  - `codex-full-v2`

Reason:

- Keep public interface simple
- Avoid inventing new public profile names

### 3. V2 uses a path registry

- Add `.my-project/path-registry.json`
- V2 harness script resolves durable file paths from the registry

Reason:

- Keep path assumptions centralized
- Make `.my-project/` relocation explicit
- Reduce duplicated hardcoded paths across scripts

### 4. V2 Harness extends current script instead of replacing Speckit

- Keep Speckit documents and hooks as the skill layer
- Upgrade Harness to own:
  - analyze gate
  - review feedback intake/status
  - delta scope state
  - tasks sync freshness
  - promotion pipeline
  - closeout blocking

Reason:

- Align with the user-approved “法 > 术” model
- Preserve existing Speckit scaffolding investment

## Workstreams

### Workstream A: Spec artifacts

- Create `specs/001-codex-v2-harness/spec.md`
- Create `specs/001-codex-v2-harness/plan.md`
- Create `specs/001-codex-v2-harness/tasks.md`

### Workstream B: CLI and manifest selection

- Add `--v2` parsing to `init-my-project`
- Validate allowed combinations
- Route to V2 manifests
- Update help text and examples

### Workstream C: V2 scaffold tree

- Build `init-files/common-v2/`
- Build `init-files/adapters/codex-v2/`
- Add V2 manifests and optional profile metadata
- Add `.my-project/` layout, raw index files, and relocated scripts/docs/workflows

### Workstream D: V2 Harness implementation

- Move runtime scripts to `.my-project/scripts/`
- Update default state template
- Add review feedback intake
- Add analyze sync/gate
- Add tasks sync freshness tracking
- Add closeout blocking for stale tasks and pending review candidates

### Workstream E: Codex V2 docs and skills

- Replace CTO/worker export with orchestrator/subagent role docs
- Update `autopilot` to orchestrator-first behavior
- Add project index guidance
- Update tooling docs to reflect built-in subagent use and no external run scripts

### Workstream F: Verification

- Dry-run V1 and V2 exports
- Real V2 export to a temp directory
- Run V2 governance validation in exported temp project

## Risks And Mitigations

- Risk: V2 path changes accidentally affect V1
  - Mitigation: keep separate source trees and manifests
- Risk: `TASKS.jsonl` drifts from `tasks.md`
  - Mitigation: add `tasks_sync` metadata and freshness gate
- Risk: analyze gate becomes nominal only
  - Mitigation: add explicit analyze sync command and before-implement enforcement
- Risk: closeout becomes noisy
  - Mitigation: keep pending review semantics simple and use a single staging file

## Validation Strategy

- CLI validation:
  - `codex --v2`
  - `codex-full --v2`
  - invalid profile + `--v2`
- Layout validation:
  - V2 root shape
  - `.my-project/` durable contents
- Harness validation:
  - `state.json` fields
  - review feedback intake exists
  - stale tasks sync fails gate
  - closeout blocks on unresolved pending review
- Documentation validation:
  - V2 AGENTS points to `.my-project/`
  - V2 tooling/roles/skills no longer rely on `scripts/run-*.sh`
