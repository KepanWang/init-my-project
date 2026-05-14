---

description: "功能实现任务清单模板"
---

# Tasks: [FEATURE NAME]

**输入**：来自 `/specs/[###-feature-name]/` 的设计文档
**前置条件**：plan.md（必需）、spec.md（用户故事必需）、research.md、data-model.md、contracts/

**测试说明**：下方示例包含测试任务。Tests 是 OPTIONAL，只有在 feature specification 明确要求时才加入。

**组织方式**：Tasks 按 user story 分组，便于每个故事独立实现和测试。

## 格式：`[ID] [P?] [Story] Description`

- **[P]**: 可并行运行（不同文件、无依赖）
- **[Story]**: 该任务所属的用户故事（例如 US1、US2、US3）
- 描述中必须包含精确文件路径

## 路径约定

- **Single project**：仓库根目录下使用 `src/`、`tests/`
- **Web app**：使用 `backend/src/`、`frontend/src/`
- **Mobile**：使用 `api/src/`、`ios/src/` 或 `android/src/`
- 下方路径默认按 single project 展示，应根据 plan.md 结构调整

<!-- 
  ============================================================================
  IMPORTANT：下方任务仅为说明格式的 SAMPLE TASKS。
  
  `/speckit-tasks` MUST 根据以下内容替换为真实任务：
  - spec.md 中的用户故事（含优先级 P1、P2、P3...）
  - plan.md 中的功能需求
  - data-model.md 中的实体
  - contracts/ 中的端点
  
  Tasks MUST 按 user story 组织，使每个故事都可以：
  - 独立实现
  - 独立测试
  - 作为 MVP 增量独立交付
  
  生成后的 tasks.md 中不要保留这些示例任务。
  ============================================================================
-->

## Phase 1: Setup（共享基础设施）

**目的**：项目初始化与基础结构

- [ ] T001 按实现计划创建项目结构
- [ ] T002 使用 [framework] 依赖初始化 [language] 项目
- [ ] T003 [P] 配置 lint 与格式化工具

---

## Phase 2: Foundational（阻塞性前置条件）

**目的**：所有 user story 开始前必须完成的核心基础设施

**⚠️ CRITICAL**：在本阶段完成前，不得开始任何 user story 工作

基础任务示例（请按项目实际情况调整）：

- [ ] T004 配置数据库 schema 与 migration 框架
- [ ] T005 [P] 实现认证/授权框架
- [ ] T006 [P] 搭建 API 路由与 middleware 结构
- [ ] T007 创建所有故事依赖的基础 models/entities
- [ ] T008 配置错误处理与日志基础设施
- [ ] T009 配置环境管理机制

**检查点**：基础设施已就绪，现在可以并行实现各 user story

---

## Phase 3: User Story 1 - [Title] (Priority: P1) 🎯 MVP

**目标**：[简述该 story 交付的内容]

**独立验证**：[如何独立验证该 story 可用]

### User Story 1 的测试（OPTIONAL - 仅在要求测试时保留） ⚠️

> **NOTE：先写这些测试，并确保它们在实现前是 FAIL 状态**

- [ ] T010 [P] [US1] 为 [endpoint] 编写 contract test：`tests/contract/test_[name].py`
- [ ] T011 [P] [US1] 为 [user journey] 编写 integration test：`tests/integration/test_[name].py`

### User Story 1 的实现

- [ ] T012 [P] [US1] 在 `src/models/[entity1].py` 中创建 `[Entity1]` model
- [ ] T013 [P] [US1] 在 `src/models/[entity2].py` 中创建 `[Entity2]` model
- [ ] T014 [US1] 在 `src/services/[service].py` 中实现 `[Service]`（依赖 T012、T013）
- [ ] T015 [US1] 在 `src/[location]/[file].py` 中实现 `[endpoint/feature]`
- [ ] T016 [US1] 补充校验与错误处理
- [ ] T017 [US1] 为 User Story 1 的操作补充日志

**检查点**：此时 User Story 1 应已完整可用，并可独立测试

---

## Phase 4: User Story 2 - [Title] (Priority: P2)

**目标**：[简述该 story 交付的内容]

**独立验证**：[如何独立验证该 story 可用]

### User Story 2 的测试（OPTIONAL - 仅在要求测试时保留） ⚠️

- [ ] T018 [P] [US2] 为 [endpoint] 编写 contract test：`tests/contract/test_[name].py`
- [ ] T019 [P] [US2] 为 [user journey] 编写 integration test：`tests/integration/test_[name].py`

### User Story 2 的实现

- [ ] T020 [P] [US2] 在 `src/models/[entity].py` 中创建 `[Entity]` model
- [ ] T021 [US2] 在 `src/services/[service].py` 中实现 `[Service]`
- [ ] T022 [US2] 在 `src/[location]/[file].py` 中实现 `[endpoint/feature]`
- [ ] T023 [US2] 与 User Story 1 组件集成（如需要）

**检查点**：此时 User Stories 1 和 2 都应可独立运行

---

## Phase 5: User Story 3 - [Title] (Priority: P3)

**目标**：[简述该 story 交付的内容]

**独立验证**：[如何独立验证该 story 可用]

### User Story 3 的测试（OPTIONAL - 仅在要求测试时保留） ⚠️

- [ ] T024 [P] [US3] 为 [endpoint] 编写 contract test：`tests/contract/test_[name].py`
- [ ] T025 [P] [US3] 为 [user journey] 编写 integration test：`tests/integration/test_[name].py`

### User Story 3 的实现

- [ ] T026 [P] [US3] 在 `src/models/[entity].py` 中创建 `[Entity]` model
- [ ] T027 [US3] 在 `src/services/[service].py` 中实现 `[Service]`
- [ ] T028 [US3] 在 `src/[location]/[file].py` 中实现 `[endpoint/feature]`

**检查点**：现在所有 user stories 都应可独立工作

---

[按需继续添加更多 user story phase，保持相同模式]

---

## Phase N: Polish 与 Cross-Cutting Concerns

**目的**：影响多个 user story 的改进项

- [ ] TXXX [P] 更新 `docs/` 中的文档
- [ ] TXXX 清理代码并做必要重构
- [ ] TXXX 优化所有故事的性能表现
- [ ] TXXX [P] 在 `tests/unit/` 中补充额外 unit tests（如有要求）
- [ ] TXXX 加固安全性
- [ ] TXXX 运行 `quickstart.md` 验证

---

## 依赖与执行顺序

### 阶段依赖

- **Setup (Phase 1)**: 无依赖，可立即开始
- **Foundational (Phase 2)**: 依赖 Setup 完成，会阻塞所有 user stories
- **User Stories (Phase 3+)**: 都依赖 Foundational 完成
  - 如果人手允许，可并行推进
  - 也可按优先级顺序串行推进（P1 → P2 → P3）
- **Polish (Final Phase)**: 依赖所有目标 user stories 完成

### User Story 依赖

- **User Story 1 (P1)**: Foundational（Phase 2）完成后即可开始，不依赖其他故事
- **User Story 2 (P2)**: Foundational（Phase 2）完成后即可开始，可与 US1 集成，但应保持可独立测试
- **User Story 3 (P3)**: Foundational（Phase 2）完成后即可开始，可与 US1/US2 集成，但应保持可独立测试

### 每个 User Story 内部

- 如果包含测试，Tests MUST 先写并先 FAIL，再开始实现
- 先 models，再 services
- 先 services，再 endpoints
- 先完成核心实现，再处理 integration
- 当前 story 完成后，再推进下一个优先级

### 并行机会

- 所有带 [P] 的 Setup 任务都可并行
- 所有带 [P] 的 Foundational 任务都可在 Phase 2 内并行
- Foundational 完成后，所有 user stories 都可并行启动（若团队容量允许）
- 单个 story 内所有带 [P] 的测试任务都可并行
- 单个 story 内所有带 [P] 的 model 任务都可并行
- 不同 user stories 可由不同成员并行推进

---

## 并行示例：User Story 1

```bash
# 同时启动 User Story 1 的全部测试（如要求测试）：
Task: "为 [endpoint] 编写 contract test：tests/contract/test_[name].py"
Task: "为 [user journey] 编写 integration test：tests/integration/test_[name].py"

# 同时启动 User Story 1 的全部 model：
Task: "在 src/models/[entity1].py 中创建 [Entity1] model"
Task: "在 src/models/[entity2].py 中创建 [Entity2] model"
```

---

## 实现策略

### MVP First（仅 User Story 1）

1. 完成 Phase 1：Setup
2. 完成 Phase 2：Foundational（CRITICAL，会阻塞所有故事）
3. 完成 Phase 3：User Story 1
4. **STOP and VALIDATE**：独立测试 User Story 1
5. 如果已就绪，则部署/演示

### 增量交付

1. 完成 Setup + Foundational → 基础设施就绪
2. 交付 User Story 1 → 独立测试 → 部署/演示（MVP!）
3. 交付 User Story 2 → 独立测试 → 部署/演示
4. 交付 User Story 3 → 独立测试 → 部署/演示
5. 每个 story 都应在不破坏前序故事的前提下增加价值

### 并行团队策略

多人协作时：

1. 团队共同完成 Setup + Foundational
2. Foundational 完成后：
   - 开发者 A：User Story 1
   - 开发者 B：User Story 2
   - 开发者 C：User Story 3
3. 各故事独立完成并集成

---

## 说明

- [P] tasks = 不同文件、无依赖
- [Story] label 用于把任务映射到具体 user story，便于追踪
- 每个 user story 都应能独立完成、独立测试
- 实现前先确认测试处于 FAIL 状态
- 每个任务或合理任务组完成后提交一次
- 可在任一 checkpoint 停下来，独立验证该 story
- 避免：模糊任务、同文件冲突、破坏独立性的跨故事依赖
