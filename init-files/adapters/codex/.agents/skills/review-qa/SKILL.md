---
name: "review-qa"
description: "执行项目 review 与验收测试 workflow。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/review.md + workflows/qa.md"
---

# Review QA

使用此 skill 执行 review 和验收测试。优先把 review 分派给 reviewer subagent，把 QA 分派给 tester subagent；主会话只汇总判断和处理 Harness 反馈闭环。

代码审查遵循 `.my-project/workflows/review.md`，验收测试遵循 `.my-project/workflows/qa.md`。主要输出应是 findings 和未测试区域。

做 review 时，先做 spec compliance，再做 code quality。检查需求一致性、架构适配、小改动纪律、错误处理、测试、安全、secrets、文档、migration 风险和部署风险。先按严重级别输出 findings，并尽量附上文件/行号。

做 QA 时，验证 acceptance criteria、user scenarios、edge cases、regressions、已记录命令和未覆盖区域。输出 scope、criteria results、test results、issues found、not-tested areas 和 release readiness。

若 review / QA 发现需要进入系统处理的问题，把摘要写入 `.harness/intake/review-feedback.md`，再运行 `python3 .my-project/scripts/harness.py sync-review-feedback`。
