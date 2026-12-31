# Project goals

AgentOS helps one person direct AI work across independent conversations and different tools. A new agent should be able to resume an assignment without inheriting a previous agent’s assumptions or needing a private chat transcript.

## Design constraints

- Keep the governing text short enough for the Owner to understand and review. State the outcome, evidence, limits and stopping conditions. Prescribe a method only when it materially improves reliability.
- Preserve independent human authorship of Human Mandates and meaningful human oversight of AI-assisted proposals.
- Use portable, human-readable records and ordinary Git. Avoid mandatory coordinators, provider memory and dedicated retrieval infrastructure.
- Optimize first for Codex. Support other clients only to the extent their actual access and verification mechanisms allow.

## Acceptance criteria

| Scenario | Observable result |
|---|---|
| A fresh session starts a general assignment | It identifies the governing revision and applicable texts without loading development history or unrelated product records. |
| A software session resumes with a stale checkout | It detects the discrepancy, protects existing work and verifies the intended revision before relying on it. |
| A required source is missing or a check fails | The agent identifies the affected work, stops that stage and reports the gap. |
| A fresh maintainer resumes substantial work | From the entry point, trace a decision to its rationale, tested revision, limits and next dependency without private chat history. |
| A user corrects a durable fact | A later session can find the correction at its source. A failed save is reported accurately. |
| The user switches providers | The user can inspect and recover the underlying rules, knowledge and history independently. |
| The Owner reviews a revision | The diff and supporting evidence show changed behavior, lost protections and unresolved decisions. |
| Upstream publishes a newer version | Continue with the approved commit. A missing or revoked pin stops governed work. |
| A private copy changes a policy or skill | Use only the installed upstream pin. Stop if effective discovery cannot be verified. |
| An instance schema is incompatible | Stop before project work and explain the required migration. |
| A release adds framework files and changes private defaults | Propose clean framework changes and a regenerated baseline. Preserve all of `user/` and local reviewer controls. Stop on conflicts. |
| An instance has no monitored repositories | Query no trackers, even if a connected board contains eligible labels. |
| A recurring assignment needs an Owner decision | Ask once, advance independent work and resume after a verified in-scope reply without replaying effects. |
| A non-software project resumes in a fresh session | Recover its objective, constraints and next action without requiring a software repository layout. |
| Authority changes during a run | Stop affected work and independently prevent unauthorized publication. |

[Current state](CURRENT_STATE.md) distinguishes these targets from demonstrated behavior.
