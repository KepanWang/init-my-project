# Handoff Protocol

Recommend a handoff when:

- The conversation reaches roughly 20-30 turns.
- A milestone has completed.
- Review, QA, deploy, or migration comes next.
- Debugging loops repeat.
- Context is polluted or contradictory.
- The AI repeats questions already answered.
- The work changes role from discovery to implementation.

Feature work should hand off through `specs/<feature>/handoff.md`. Project-wide state belongs in `SESSION_SUMMARY.md`.
