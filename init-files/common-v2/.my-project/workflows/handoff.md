# Handoff Workflow

只有在 session-check 判断为 `handoff-recommended` 或 `handoff-required` 时，才创建/更新 `specs/<feature>/handoff.md`。

## 模板

```md
# Handoff: <feature>

## 当前目标

## 事实源文件

## 当前状态

## 已完成工作

## 进行中

## 未开始

## 验证结果

### 通过

### 失败

### 未运行

## 已知问题

## 失败尝试 / 不要重复

## 已做决策

## 用户偏好 / 明确指令

## 建议下一步

## 停止条件

## 建议的新 Session Prompt
```

新 session prompt 必须要求先读 source files，不依赖聊天历史。若当前阶段足够简单，可只更新 `.my-project/SESSION_SUMMARY.md` 而不生成 feature handoff。
