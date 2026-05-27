---
name: "skill-development"
description: "Use when creating, editing, evaluating, or tightening project skills under .agents/skills. Especially use when checking whether realistic prompts trigger a skill, when adding workflow behavior, or when a skill should be tested by subagents."
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/skill-development.md"
---

# Skill Development

Use this skill to build project skills with behavior tests.

Follow `.my-project/workflows/skill-development.md`.

## Required Shape

- Keep `description` focused on trigger conditions.
- Keep the body concise and actionable.
- Put long references or scripts in sibling files.
- Do not copy one-off chat history into a skill.

## Testing

Prefer subagent or isolated-session tests:

1. natural prompt that should trigger the skill
2. explicit request naming the skill
3. pressure prompt that tempts the agent to skip the workflow

For each test, ask the subagent to report:

- whether the skill was invoked
- whether any action happened before invocation
- which instructions were followed
- where behavior still leaked or over-triggered

Main session reviews summaries and adjusts the skill; it should not carry full transcripts unless debugging the skill itself.

Register prompts and summarized results in `.my-project/skill-tests/trigger-prompts.json` or a nearby skill `tests/` file.
