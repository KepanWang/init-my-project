# init-my-project

`init-my-project` 是一套 AI 协作项目初始化与治理框架。

它不是普通的文件模板工具，也不是单纯的 CLI scaffold。它的核心目标是把一个 AI 参与的软件项目，从“聊天里临时推进”升级为“仓库内可追踪、可审计、可复用的协作系统”。

这套框架围绕几个核心机制工作：

- SPA / Spec Kit 阶段推进机制
- Harness 状态机与治理门禁
- 多角色 subagent 协作机制
- durable facts 与项目记忆机制
- skill 创建与经验沉淀机制
- scaffold maintenance 与上下文治理机制
- profile adapter 机制，用于适配 Codex、OpenCode 等不同 AI 工具

## 设计逻辑

AI 协作项目最大的问题不是“能不能写代码”，而是：

- 需求是否被澄清并稳定记录
- 决策是否有事实源
- 任务是否有 canonical source
- 主会话是否被过多上下文拖垮
- 经验是否能从一次性聊天变成可复用能力
- 不同 AI 工具是否能共享同一套项目规则
- 长期项目是否能治理任务、记忆、文档和上下文膨胀

`init-my-project` 的设计逻辑是：把这些协作规则预先初始化进目标项目，让 AI agent 不只依赖聊天历史，而是围绕仓库里的事实源持续工作。

## 一条完整的协作路径

导出后的项目默认围绕下面的路径推进：

```text
discovery
-> specify
-> clarify
-> plan
-> tasks
-> analyze
-> implement
-> review / qa
-> closeout
-> lessons / skill
```

这条路径把需求、计划、实现、验证和经验沉淀拆成明确阶段。每个阶段都对应项目内的 workflow、状态文件、治理脚本或工具适配层，避免 agent 直接从一句需求跳到代码实现。

## 核心机制

### 1. SPA / Spec Kit 阶段推进机制

项目工作不是直接从一句需求跳到实现，而是按阶段推进：

- `discovery`：澄清项目上下文和模糊需求，形成 accepted discovery。
- `specify`：把需求写成可执行规格。
- `clarify`：补齐规格里的关键不确定性。
- `plan`：形成技术计划和实施策略。
- `tasks`：拆解成可执行任务。
- `analyze`：在实现前发现结构性风险。
- `implement`：按任务边界执行实现。

其中 `specify / clarify / plan / tasks / analyze` 这些阶段必须显式走对应 Spec Kit skill 或 adapter，不应被泛化成普通 plan 或普通 todo list。

如果 analyze 发现 CRITICAL/HIGH 问题或大量结构性问题，流程会回到 planner 或对应 subagent 修正，再重新 analyze，通过后才进入 implement。

### 2. Harness 状态机机制

Harness 是项目运行时控制面。

它负责维护：

- 当前项目状态
- accepted discovery
- active goal
- current feature
- closeout 类型
- governance 校验
- managed block hashes
- durable facts 同步

导出后的项目会包含：

- `.harness/state.json`
- `.harness/intake/discovery.md`
- `.my-project/scripts/harness.py`
- `.my-project/scripts/validate-governance.sh`

Harness 的作用是让项目推进有状态、有门禁、有收尾，而不是靠 agent 临场记忆。

### 3. 多角色 Subagent 协作机制

Codex profile 默认把主会话定位为 CEO / orchestrator。

主会话不应该长期持有所有上下文，而是按工作性质调度不同角色：

- `product-manager`：需求与产品判断
- `cto`：技术路线与架构判断
- `planner`：计划拆解
- `engineer` / `implementer`：实现
- `tester`：测试与验证
- `reviewer` / `analyzer`：审查与风险发现
- `customer-manager`：用户视角与体验反馈
- `scaffold-manager`：脚手架治理与维护

这样做的目的不是形式化分工，而是避免主会话上下文膨胀，让复杂项目可以被拆成多个清晰职责的执行单元。

### 4. Durable Facts 与项目记忆机制

项目中长期有效的信息不应该只存在聊天里。

框架会把稳定事实沉淀到 `.my-project/`：

- `PROJECT.md`
- `DECISIONS.md`
- `RUNBOOK.md`
- `TASKS.jsonl`
- `SESSION_SUMMARY.md`
- `memory/lessons-learned.md`

其中：

- `specs/<feature>/tasks.md` 是 feature 任务的 canonical source。
- `.my-project/TASKS.jsonl` 只保存 active window。
- lessons 记录可复用经验。
- decisions 记录长期有效设计选择。
- session summary 保持跨会话连续性。

### 5. Skill 创建与经验沉淀机制

当某次调研、排障、实现或复盘形成可复用方法时，框架鼓励先写入 lessons，再在 profile 支持时提升为项目内 skill。

经验沉淀路径是：

```text
一次聊天里的经验
-> lessons-learned
-> 项目内 skill
-> 未来可复用 workflow
```

这样，项目经验可以被后续 agent 重新触发和执行，而不是每次从零解释。

### 6. Scaffold Maintenance 机制

长期 AI 项目会自然出现上下文和文件膨胀。

因此框架提供 scaffold-maintenance 工作流，用来治理：

- `TASKS.jsonl` active window 过大
- durable facts 重复或膨胀
- workflow 文档过长
- 过期经验需要归档
- common 模板与 adapter 之间出现漂移

主会话只做轻量检查，具体压缩、归档、去重和维护交给 scaffold-maintenance subagent 或独立流程。

### 7. Profile Adapter 机制

框架把共享规则和工具专属规则分开。

- `init-files/common/`：工具中立的 Harness 法则层。
- `init-files/adapters/codex/`：Codex 专属 skills、角色章程、tooling guide 和 Spec Kit scaffold。
- `init-files/adapters/opencode/`：OpenCode 专属 commands、tooling guide 和 Spec Kit adapter。
- `init-files/manifests/`：控制每个 profile 实际导出哪些文件。
- `init-files/profiles/`：面向人的 profile 描述。

这样同一套项目治理逻辑可以适配不同 AI 工具，而不会把所有工具规则混在一个 common 模板里。

## 导出后会得到什么

根据 profile 不同，目标项目会获得一组可治理的项目基础设施：

- 根目录 `AGENTS.md`
- `.harness/` 状态机和 intake 文件
- `.my-project/` durable facts、memory、goals、raw 索引、workflow 文档和脚本
- `.my-project/scripts/harness.py`
- `.my-project/scripts/validate.sh`
- `.my-project/scripts/validate-governance.sh`
- profile 专属 tooling guide
- Codex 或 OpenCode 专属 adapter
- Codex profile 下的项目内 skills 与角色章程
- 可选的预览部署占位脚本

初始导出不会包含 `specs/<feature>/`。feature spec 应该在真实需求出现后再创建。

## Profile

常用 profile：

- `minimal`：最小 Harness 项目骨架，包含 `AGENTS.md`、`.harness`、`.my-project` durable facts 和最小治理脚本。
- `common`：工具中立的完整 Harness 法则层，包含 workflows、docs 和治理脚本。
- `codex`：默认 profile，在 common 基础上加入 Codex skills、Spec Kit 技能层、角色章程和 Codex tooling guide。
- `codex-full`：在 `codex` 基础上额外加入预览部署占位脚本。
- `opencode`：在 common 基础上加入 OpenCode Spec Kit scaffold、command adapters 和 OpenCode tooling guide。
- `opencode-full`：在 `opencode` 基础上额外加入预览部署占位脚本。

默认 profile 是 `codex`。如果目标工作环境是 OpenCode，需要显式选择 `opencode` 或 `opencode-full`。

## 快速使用

主命令格式：

```bash
init-my-project <target> [profile] [options]
```

预览默认 Codex 导出：

```bash
./init-my-project /path/to/target --dry-run --no-git-init
```

导出默认 Codex 模板：

```bash
./init-my-project /path/to/target
```

导出 OpenCode 模板：

```bash
./init-my-project /path/to/target opencode
```

导出最小模板：

```bash
./init-my-project /path/to/target minimal
```

强制覆盖已有文件：

```bash
./init-my-project /path/to/target --force
```

常用选项：

- `--dry-run`：只预览，不落盘。
- `--force`：覆盖已存在文件。
- `--no-git-init`：跳过 `git init`。
- `--local-source DIR`：强制使用本地模板目录。
- `--repo URL --ref REF`：强制从远程仓库 clone 指定版本。
- `--full`：在支持时等价于 `codex-full` 或 `opencode-full`。

模板来源优先级：

```text
显式 --local-source / --repo / --ref
-> 已安装 bundle
-> 当前 checkout
-> 默认远端 clone
```

## 安装为系统命令

从当前仓库安装：

```bash
./scripts/install-bundle.sh --prefix ~/.local
```

验证：

```bash
~/.local/bin/init-my-project --help
```

安装后，`~/.local/bin/init-my-project` 是一个 wrapper，真正的脚本和模板会复制到：

```bash
~/.local/share/init-my-project
```

因此安装后不依赖当前 checkout 目录继续存在。

## 打包分发

生成可分发 bundle：

```bash
./scripts/package-bundle.sh
```

生成物：

- `dist/init-my-project-bundle.tar.gz`
- `dist/install-from-tarball.sh`

在目标机器安装：

```bash
./install-from-tarball.sh --prefix ~/.local
```

如果 tarball 文件名或路径不是默认值，也可以显式指定：

```bash
./install-from-tarball.sh /path/to/init-my-project-bundle.tar.gz --prefix ~/.local
```

## 仓库结构

- `init-my-project`：主导出脚本。
- `init-files/common/`：工具中立的 Harness 法则层和 `.my-project` 模板。
- `init-files/common/.my-project/workflows/`：可复用 workflow 的事实源。
- `init-files/adapters/codex/`：Codex 专用 adapter、skills、角色章程和 Spec Kit scaffold。
- `init-files/adapters/opencode/`：OpenCode 专用 adapter、commands 和 tooling guide。
- `init-files/manifests/`：profile 到导出文件的复制清单。
- `init-files/profiles/`：面向人的 profile 描述。
- `scripts/install-bundle.sh`：把当前仓库复制安装为系统命令。
- `scripts/package-bundle.sh`：构建可分发 bundle。
- `scripts/install-from-tarball.sh`：从 tarball 安装 bundle。

## 快速验证

本地开发常用：

```bash
bash -n init-my-project
./init-my-project /tmp/init-my-project-test --local-source . --dry-run --no-git-init
./scripts/package-bundle.sh
./dist/install-from-tarball.sh --prefix /tmp/init-my-project-prefix
/tmp/init-my-project-prefix/bin/init-my-project /tmp/init-my-project-out minimal --no-git-init
```

## 设计边界

- common 模板保持工具中立。
- 工具专属规则放在 `init-files/adapters/<tool>/`。
- workflow 行为先沉淀到 `init-files/common/.my-project/workflows/`，adapter 只做轻量包装。
- 初始导出不包含 `specs/<feature>/`，真实 feature 应在需求出现后创建。
- 导出脚本默认非破坏性，避免覆盖目标项目已有工作。
- 长期有效的项目事实写入 `.my-project/`，不要只留在聊天上下文中。
