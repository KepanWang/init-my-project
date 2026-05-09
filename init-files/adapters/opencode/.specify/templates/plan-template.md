# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: 来自 `/specs/[###-feature-name]/spec.md` 的功能规格说明

**Note**: 本模板由 `/speckit.plan` 命令填写。执行流程见 `.specify/templates/plan-template.md`。

## Summary

[从 feature spec 提炼：核心需求 + research 得出的技术方向]

## Technical Context

<!--
  ACTION REQUIRED：请将本节替换为项目的真实技术细节。
  这里的结构只用于指导迭代，不是最终内容。
-->

**Language/Version**: [e.g., Python 3.11, Swift 5.9, Rust 1.75 or NEEDS CLARIFICATION]  
**Primary Dependencies**: [e.g., FastAPI, UIKit, LLVM or NEEDS CLARIFICATION]  
**Storage**: [if applicable, e.g., PostgreSQL, CoreData, files or N/A]  
**Testing**: [e.g., pytest, XCTest, cargo test or NEEDS CLARIFICATION]  
**Target Platform**: [e.g., Linux server, iOS 15+, WASM or NEEDS CLARIFICATION]
**Project Type**: [e.g., library/cli/web-service/mobile-app/compiler/desktop-app or NEEDS CLARIFICATION]  
**Performance Goals**: [domain-specific, e.g., 1000 req/s, 10k lines/sec, 60 fps or NEEDS CLARIFICATION]  
**Constraints**: [domain-specific, e.g., <200ms p95, <100MB memory, offline-capable or NEEDS CLARIFICATION]  
**Scale/Scope**: [domain-specific, e.g., 10k users, 1M LOC, 50 screens or NEEDS CLARIFICATION]

## Constitution Check

*GATE：进入 Phase 0 research 前必须通过；完成 Phase 1 design 后要重新检查。*

[根据 constitution 文件填写 gate 检查项]

## Project Structure

### Documentation（当前 feature）

```text
specs/[###-feature]/
├── plan.md              # 本文件（/speckit.plan 输出）
├── research.md          # Phase 0 输出（/speckit.plan）
├── data-model.md        # Phase 1 输出（/speckit.plan）
├── quickstart.md        # Phase 1 输出（/speckit.plan）
├── contracts/           # Phase 1 输出（/speckit.plan）
└── tasks.md             # Phase 2 输出（/speckit.tasks，非 /speckit.plan 创建）
```

### Source Code（仓库根目录）
<!--
  ACTION REQUIRED：将下方占位目录树替换为该功能对应的真实结构。
  删除未使用选项，并用真实路径展开最终结构（例如 `apps/admin`、`packages/something`）。
  最终 plan 中不要保留 Option 标签或占位说明。
-->

```text
# [REMOVE IF UNUSED] Option 1: Single project (DEFAULT)
src/
├── models/
├── services/
├── cli/
└── lib/

tests/
├── contract/
├── integration/
└── unit/

# [REMOVE IF UNUSED] Option 2: Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/

# [REMOVE IF UNUSED] Option 3: Mobile + API (when "iOS/Android" detected)
api/
└── [same as backend above]

ios/ or android/
└── [platform-specific structure: feature modules, UI flows, platform tests]
```

**Structure Decision**: [记录最终采用的结构，并引用上方真实目录]

## Complexity Tracking

> **仅在 Constitution Check 出现必须解释的违规项时填写**

| Violation | 原因 | 更简单方案为何被拒绝 |
|-----------|------------|-------------------------------------|
| [例如：第 4 个 project] | [当前需求] | [为什么 3 个 project 不够] |
| [例如：Repository pattern] | [具体问题] | [为什么直接访问 DB 不够] |
