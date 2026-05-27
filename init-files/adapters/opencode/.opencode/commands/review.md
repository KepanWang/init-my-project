---
description: 审查变更的正确性与风险
agent: plan
---

遵循 `.my-project/workflows/review.md`。

尽量给 findings 标注文件和行号，并按优先级排序。

审查需求一致性、架构适配、小改动纪律、错误处理、测试、安全、secrets、文档、migration 风险和部署风险。

先输出 findings，并按 critical、major、minor 分组。附上已执行验证，以及 approve/request-changes/blocked 建议。

用户请求：

$ARGUMENTS
