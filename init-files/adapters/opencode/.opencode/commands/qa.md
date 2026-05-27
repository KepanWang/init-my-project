---
description: 基于事实源标准执行验收 QA
agent: build
---

遵循 `.my-project/workflows/qa.md`。

使用已记录命令，并明确报告未测试区域。

验证 acceptance criteria、user scenarios、edge cases、regressions、已记录命令和未覆盖区域。优先使用 `.my-project/PROJECT.md`、`.my-project/RUNBOOK.md` 或 `scripts/validate.sh` 中的真实命令。

输出 QA 报告，包含 scope、criteria results、test results、issues found、not-tested areas 和 release readiness。

用户请求：

$ARGUMENTS
