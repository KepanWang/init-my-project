# Experience Candidate Layer

此目录是项目级经验与 bootstrap 模板更新之间的缓冲层。

## 目的

- 存放从一个或多个项目提取出的经验候选。
- 将通用候选与项目专属候选分开。
- 让定时任务可以追加和汇总经验，而不直接修改 `init-files/` 模板。

## 流程

1. 某次 session 产生事实、决策、规则或运维经验。
2. 长期项目知识先写入项目文档。
3. 跨项目候选再追加到这里。
4. 定时提取任务对候选去重并汇总。
5. 最后由人工审查决定是否提升到 bootstrap 模板。

## 文件

- `common-candidates.md`: 可能适用于多个项目的候选。
- `project-specific-candidates.md`: 只对特定项目或类别有效的候选。
- `daily-summary.md`: 定时任务生成的去重汇总。
- `review-queue.md`: 模板更新的人工提升队列。
