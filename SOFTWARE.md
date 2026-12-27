# Software governance

Apply the [Constitution](CONSTITUTION.md) and these rules to software work, including software that operates this system. Use only relevant stages. Direct, coordinated, delegated and automated work share the same safeguards.

## Start from verified evidence

Identify the requested outcome, authorized actions, target environment and applicable path instructions. Resolve an explicit revision to a commit or independently verify the live default branch and commit. Compare local instructions, branch, ancestry, task changes and working state with that evidence. Preserve local work. For read-only reviews use verified remote evidence without changing refs. For implementation fetch the base and synchronize only by safe fast-forward. Stop affected work on unexplained divergence.

Treat projects independently. For linked changes verify each scope, interface, compatibility window and integration order. Pause dependent work if a prerequisite fails. Keep private evidence isolated.

## Required project documentation

Every new software project requires root `AGENTS.md` and `README.md`. Use the following default structure. Combine or adapt supporting documents for project size, complexity or ecosystem conventions. Explain material deviations and link equivalent records from `AGENTS.md`. Avoid empty files and duplicated knowledge.

| Location | Responsibility |
|---|---|
| `AGENTS.md` | Concise governance discovery, local safeguards, knowledge map, tracker and starting checks |
| `README.md` | Human-readable purpose, capabilities and getting started |
| `docs/PRODUCT.md` | Approved behavior, user journeys, requirements and acceptance criteria |
| `docs/ARCHITECTURE.md` | Responsibilities, interfaces, data flows, constraints and implementation map |
| `docs/DEVELOPMENT.md` | Setup, commands, verification, delivery and recovery |
| `docs/DECISIONS.md` | Significant decisions, rationale, consequences and supersession |
| `docs/CURRENT_STATE.md` | Unresolved risks, evidence gaps and essential continuity information |
| `docs/evidence/` | Substantial supporting evidence when warranted |

Use relative links within the repository. A fresh authorized session must be able to resume without a coordinator, previous chats or shared memory. Assess existing projects proportionately. Migrate only with authorization. Inventory unique requirements, evidence, safeguards and references before consolidation. Verify coverage and links before retiring records.

## Trace intent and maintain continuity

The Owner controls product intent and priorities. Approved specifications establish expected behavior. Source establishes implementation, tests establish their coverage and observations establish results under stated conditions. Report discrepancies. Never redefine requirements to conceal a defect.

Use the designated tracker for tasks and Git for routine history. Check existing issues and changes before creating work. Retrieve relevant decisions, risks and acceptance criteria. For interruptions record only otherwise missing context in the existing work item, including branch, tested revision, pending changes and next check. Distinguish branch progress from released behavior.

Keep changed specifications, implementation, tests and operating guidance together. Record consequential rationale and unique evidence. Replace resolved active notes. Avoid parallel handoffs and session logs. Shared memory authority grants no product publication rights.

## Build and verify

For substantial changes establish acceptance examples, exclusions, risks, a short plan and a recovery path. Trace affected journeys across producers, consumers, supported platforms and failure paths. Resolve consequential ambiguity with the Owner.

Prefer simple, observable, testable boundaries and maintained native capabilities. Justify dependencies and automation by demonstrated need. Preserve compatibility, accessibility, privacy and data integrity. Separate development, test and production. Never substitute a live system for missing test facilities.

Reproduce defects where feasible, correct root causes and add regression coverage. Scale verification to risk. Check documentation links and examples, affected interfaces, restart and recovery, and real interactions as applicable. Compare performance under matched conditions. Distinguish static checks, simulations, builds and physical evidence. Run independent checks even when others are blocked. Never weaken checks to pass. Missing mandatory evidence blocks its stage.

## Review, publish and recover

Implementation alone stays local. Use a dedicated task branch and reviewed pull request by default, including for project notes. Direct publication requires an explicitly authorized project exception for purely factual memory updates. Never use it for instructions, specifications, procedures, code, configuration, tests, automation or mixed changes.

Before committing, verify the latest remote base and inspect the complete diff, including new files and staged content. Reassess movement and isolate unrelated work. For consequential changes perform a separate failure-focused review. Distinguish self-review from independent review.

A request to open a pull request authorizes the necessary task-branch push and opening the request. Leave it open. Explicit authorization to land includes review, merge and safe task-branch cleanup within scope. Honor stricter limits. Reconfirm the reviewed head and base, required approvals, resolved feedback and successful checks before merging. Repeat affected checks after changes. Verify the remote result. Remove only authorized, unchanged task branches whose work is preserved.

Deployment and release require separate authority. Verify running versions, compatibility, capacity, backups and recovery before rollout. Protect in-flight work. Check health, representative journeys, saved results and repeat operation. Release only after acceptance. On failure contain harm, preserve sanitized evidence and restore safely within authority.

Report status per target, including revisions, checks, gaps, next safe steps and residual risks. Distinguish local, published, merged and deployed outcomes.
