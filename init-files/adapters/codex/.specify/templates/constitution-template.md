# [PROJECT_NAME] Constitution
<!-- 示例：Spec Constitution、TaskFlow Constitution 等 -->

## Core Principles

### [PRINCIPLE_1_NAME]
<!-- 示例：I. Library-First -->
[PRINCIPLE_1_DESCRIPTION]
<!-- 示例：每个功能从独立库开始；库必须自包含、可独立测试、有文档；目的必须清晰，不能只是组织上的拆分 -->

### [PRINCIPLE_2_NAME]
<!-- 示例：II. CLI Interface -->
[PRINCIPLE_2_DESCRIPTION]
<!-- 示例：每个库都通过 CLI 暴露能力；文本输入输出协议：stdin/args → stdout，errors → stderr；支持 JSON + human-readable 格式 -->

### [PRINCIPLE_3_NAME]
<!-- 示例：III. Test-First（NON-NEGOTIABLE） -->
[PRINCIPLE_3_DESCRIPTION]
<!-- 示例：TDD 强制执行：先写测试 → 用户确认 → 测试失败 → 再实现；严格执行 Red-Green-Refactor 循环 -->

### [PRINCIPLE_4_NAME]
<!-- 示例：IV. Integration Testing -->
[PRINCIPLE_4_DESCRIPTION]
<!-- 示例：需要 integration tests 的重点区域：新库契约测试、契约变更、服务间通信、共享 schema -->

### [PRINCIPLE_5_NAME]
<!-- 示例：V. Observability、VI. Versioning & Breaking Changes、VII. Simplicity -->
[PRINCIPLE_5_DESCRIPTION]
<!-- 示例：文本 I/O 保证可调试性；要求 structured logging；或：采用 MAJOR.MINOR.BUILD 版本格式；或：从简单开始，遵循 YAGNI -->

## [SECTION_2_NAME]
<!-- 示例：Additional Constraints、Security Requirements、Performance Standards 等 -->

[SECTION_2_CONTENT]
<!-- 示例：技术栈要求、合规标准、部署策略等 -->

## [SECTION_3_NAME]
<!-- 示例：Development Workflow、Review Process、Quality Gates 等 -->

[SECTION_3_CONTENT]
<!-- 示例：代码评审要求、测试 gate、部署审批流程等 -->

## Governance
<!-- 示例：Constitution 高于其他实践；修改必须附带文档、审批和迁移计划 -->

[GOVERNANCE_RULES]
<!-- 示例：所有 PR/review 都必须验证合规性；复杂度必须有理由；运行时开发指导使用 [GUIDANCE_FILE] -->

**Version**: [CONSTITUTION_VERSION] | **Ratified**: [RATIFICATION_DATE] | **Last Amended**: [LAST_AMENDED_DATE]
<!-- 示例：Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->
