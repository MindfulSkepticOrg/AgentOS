---
id: development-workflow
scope: software
---

# Development Workflow

Apply the [Software Development Mandates](10-SOFTWARE-MANDATES.md) throughout. Use only the stages relevant to the assignment. For a question, verify authority and relevant evidence, then answer directly.

## 1. Verify governance

The Owner maintains and releases governance as plain-language Markdown. Agents have read-only access. Use the available authorized repository tools. Interactive work requires no dedicated reader, executable policy or separate manifest.

### Start every assignment

1. **Select the release.** Use the governance source designated by the Owner. Examine all pages of live tags. Choose the highest stable tag of the form `vX.Y.Z` by comparing its three nonnegative integers in order. Exclude prereleases, suffixes and leading zeros except zero itself. Resolve the tag to its full commit ID, following annotated tags to the commit.
2. **Check completeness.** Inspect the complete root listing at that commit. Require the three documents below. Include every additional root file named with two digits, a hyphen, a title and `.md`. Each number must be unique. Additional documents follow 20 and remain subordinate to the three core documents. Stop on ambiguous numbering, missing required documents, unexpected file types in the numbered set or unresolved references to required policies.
3. **Read the release.** Retrieve the complete contents in numeric order, Constitution first. Verify each file is a regular file from the selected commit. Match its path, content identity and size to the commit tree using repository metadata and available integrity checks. Check the required headers below. Reject empty, truncated, substituted or unverifiable content. Read all documents before acting and apply each within its scope.
4. **Confirm the result.** Repeat the live tag selection and confirm the same tag and commit. Record `tag@commit` and the filenames read. If verification fails, stop and report the failed step. Never use an older release, a branch tip, a cached copy or a prior conversation as a substitute. Never inspect credentials or seek broader access.

| Required file | Header id | Header scope |
|---|---|---|
| [00-CONSTITUTION.md](00-CONSTITUTION.md) | `constitution` | `all` |
| [10-SOFTWARE-MANDATES.md](10-SOFTWARE-MANDATES.md) | `software-mandates` | `software` |
| `20-DEVELOPMENT-WORKFLOW.md` | `development-workflow` | `software` |

### Continue safely

Before each write or push, the authorized executor must repeat the live selection and verify that the same release and complete document set still apply. If the source is unavailable or the release changes, stop, preserve pending work and repeat startup verification before reassessing the assignment.

Delegated agents and hosted runs may use a complete verified handoff from the authorized parent or runner. Require the texts, ordered file list and exact revision. Reject incomplete or inconsistent handoffs. The executor remains responsible for rechecks.

For unattended publication, require an independent automated check that blocks publication if verification fails or the revision changes. Keep implementation details in the consuming automation.

## 2. Establish scope and revision

Identify the requested outcome, authorized actions, target repositories, applicable path instructions and relevant environment. For substantial changes state a short plan, observable success criteria and recovery path. Reassess when evidence changes.

For multiple projects, resolve the requested set once. Identify dependencies, shared interfaces, compatibility windows and safe integration order. Apply the same checks separately to each target. Share only authorized interface facts and nonsensitive summaries. Pause dependent work when a prerequisite fails. Continue independent authorized work and report partial results. Never undo a successful publication merely to compensate for another failure.

Request only the narrow permissions needed for authorized operations. Treat environment restrictions as capability limits. Never bypass them.

### Verify the working revision

Verify repository identity and working state. Honor an explicit revision by resolving it to a commit and comparing it with the actual checkout. Otherwise discover the live default branch and commit independently of local tracking refs.

For implementation, fetch the intended base and compare HEAD, tracking ref and live commit before inspecting implementation. Explicitly fetch a missing or stale default ref in a narrow clone. A task or PR head may legitimately differ from its base.

For read-only work compare without changing the checkout or refs. Report any unavailable history. Stop affected review or edits if the requested revision cannot be verified.

Preserve unrelated edits and assigned branches. Fast-forward only when safe and authorized, or isolate work from a verified base. Reread applicable instructions after synchronization.

Confirm the relevant running revision and configuration before drawing conclusions about deployed behavior.

### Project documentation standard

Use the following structure by default for software projects.

| Location | Responsibility |
|---|---|
| `AGENTS.md` | Agent entry point, governance discovery, project knowledge map, specific safeguards and justified exceptions |
| `README.md` | Human introduction, purpose, capabilities and links to getting started |
| `docs/PRODUCT.md` | Intended behavior, user journeys, requirements, business rules and acceptance criteria |
| `docs/ARCHITECTURE.md` | System structure, responsibilities, interfaces, data flows, constraints and implementation map |
| `docs/DEVELOPMENT.md` | Setup, environments, commands, testing, integration, deployment and recovery |
| `docs/DECISIONS.md` | Significant decisions, rationale, consequences and superseded choices |
| `docs/CURRENT_STATE.md` | Current limitations, unresolved risks, verification gaps and information needed to resume work |
| `docs/evidence/` | Supporting investigations, measurements and other substantial evidence when needed |

Keep `AGENTS.md` and `README.md` at the repository root. Consolidate durable project documentation under `docs/`. Use relative links within the repository.

Keep `AGENTS.md` short. Identify the governance source, required startup verification, authoritative project records, designated task tracker and starting point for verification. Link to detailed guidance instead of reproducing shared governance, specifications or operating procedures.

Keep `README.md` informational and understandable without knowledge of the development system. Describe the project accurately and link to authoritative documentation. Do not derive requirements or instructions from an informational overview.

Use only applicable documents. Small projects may combine responsibilities. Large projects may split documents by subject and provide concise indexes. Keep the standard names as entry points where practical. Add files or directories only for a distinct need. Avoid empty templates, duplicate indexes and parallel documentation systems.

Keep instructions, technical reference, explanations and historical evidence distinguishable. Label historical material clearly. Preserve useful evidence without presenting obsolete procedures as current.

Respect established ecosystem conventions, generated documentation and justified project-specific structures. Make material differences discoverable from the project entry point.

### Adoption and migration

Apply the standard during new project setup. For existing projects, assess conformance during authorized setup, migration or reassessment. Reuse existing material and recommend proportionate corrections.

Before reorganizing documentation, inventory existing knowledge and references. Preserve approved requirements, unique evidence, decisions, rationale, open risks and safeguards. Consolidate overlapping material, update affected references and verify equivalent coverage before retiring obsolete files.

Documentation migration requires appropriate authority and follows the normal review and publication process. Do not reorganize unrelated material during ordinary assignments.

## 3. Trace intent and impact

Begin with the requested outcome and relevant project records. Follow links to the necessary detail. Read the applicable specification, acceptance checks, decisions, open risks and implementation map.

Compare actual source and tests at the target revision with intended behavior. Expand the investigation when dependencies or discrepancies warrant it.

### Specify the outcome

Establish what should happen, for whom, why and how success will be observed. Identify constraints, exclusions, failure behavior and recovery expectations. Separate product requirements from implementation choices.

For new or changed behavior, establish clear acceptance criteria before implementation. Use concrete examples or scenarios where useful. Resolve consequential ambiguities with the Owner. Label reasonable assumptions and preserve unanswered questions.

For defects, establish expected and actual behavior, reproduce the problem where feasible and identify the underlying cause. Preserve intended behavior and define a regression check.

For specification reviews, inspect the requested comparison range or relevant history, staged and unstaged changes separately, and relevant new files. Compare intended behavior with implementation, tests and available observations. Identify discrepancies, consequences and missing evidence. Group proposed resolutions for Owner decision where needed.

### Trace the whole system

Follow affected journeys across producers, consumers, storage, interfaces and supported platforms. Include failure, interruption, retry and recovery.

Evaluate equivalent features on each platform by default. A screenshot alone does not limit scope. Check current platform and accessibility guidance.

For user-facing changes compare triggers, wording, actions, progress, dismissal and recovery. Explain exclusions and significant deviations.

### Plan proportionately

For substantial changes, translate the agreed outcome into a technical approach and small, independently verifiable steps. Identify affected components, dependencies, compatibility requirements, risks, verification and recovery.

Check the plan against the specification, architecture and existing decisions before implementation. Resolve conflicts within delegated authority.

Keep simple plans in the working conversation. Persist a plan when coordination, complexity, interruption or future work requires it. Use existing project records or the designated tracker. Avoid duplicating task state or creating routine planning artifacts.

## 4. Implement and preserve knowledge

Use a dedicated task branch except for the memory-only path in §6. Keep implementation, affected specifications, acceptance checks, tests and operating guidance in the same reviewed change.

Work in focused, verifiable increments. Follow existing architectural boundaries and conventions. Keep changes traceable to the intended outcome. Validate assumptions as implementation progresses and reassess the plan when evidence changes.

Fix causes of recurring failures and add regression coverage for defects. When mistakes arise from missing knowledge, unclear interfaces, weak diagnostics or inadequate checks, address the underlying deficiency within scope. Prefer improving the system over accumulating instructions.

Keep sensitive data, signing material, private artifacts and verbose logs out of commits. Use synthetic fixtures and isolated resources.

### Maintain project knowledge

After substantive work, update affected authoritative records within authorization. Honor opt-outs from discretionary memory saves.

- Keep specifications and acceptance criteria aligned with approved intent.
- Update architecture, implementation references and operating guidance when responsibilities, interfaces, commands or procedures change.
- Keep the human overview accurate when user-visible capabilities or setup change.
- Record a dated decision when future maintainers could miss significant constraints, rationale or trade-offs. Include context, sources, consequences, superseded choices and migration or testing implications. Link earlier records and identify which decisions apply.
- Capture durable outcomes, unresolved dependencies, evidence revisions, limitations and the next useful check. Replace resolved active items while preserving historical evidence.
- Preserve unique supporting evidence where it adds lasting value. Summarize findings and link to the evidence.

Skip duplicate notes, routine changelogs, conversation transcripts and session-specific handoffs. Consolidate durable information into existing records. Do not create a second memory store for coordinated work.

If recording is blocked, report the unsaved proposal.

## 5. Verify by risk and capability

Discover available tools, permissions, dependencies and target capabilities. Run focused checks for isolated low-risk work. Otherwise run the project’s portable suite first, then applicable checks below. Run independent checks even when another is blocked.

| Change | Evidence to obtain |
|---|---|
| Documentation or automation | Check affected links and heading references, including nested documentation. Verify examples, commands, sensitive content and rendered meaning. Compare guidance with actual behavior. Exercise a failing case for changed checks. Text alone needs no unrelated builds. |
| UI or interaction | Exercise real served assets, startup and interactions where possible. Build affected native targets. Check narrow layouts, navigation, accessibility and recovery. |
| Shared logic, services or protocols | Test every affected consumer, integration boundaries, compatibility, invalid input, contention, interruption and cleanup. Check security and data integrity. |
| Lifecycle or persistence | Verify restart, cancellation, partial results, preservation of existing data and a second successful operation. |
| Performance or timing | Compare with a known-good revision under matched inputs, build, load and environment. Measure sustained behavior, resource peaks and completion separately. |
| Physical or live dependencies | Use authorized hardware or environments for claims that require them. Keep simulation limits explicit. |

### Verification and feedback

Compare the completed change with its acceptance criteria, affected contracts and relevant failure paths. Identify unverified requirements explicitly. Check consistency between specifications, implementation, tests and operating guidance.

Prefer fast, deterministic checks that can run independently. Preserve representative integration and end-to-end testing where smaller checks cannot establish the outcome.

Automate critical checks and recurring failure detection where warranted. Include broken references, documentation drift, architectural violations and other recurring regressions when they present meaningful risk. Use existing tools and continuous integration where practical.

Keep checks understandable, maintainable and actionable. Failure messages should identify the problem, relevant location and useful corrective action where feasible.

When verification fails, investigate the cause, correct it within scope and repeat affected checks. Never weaken a requirement, assertion or safeguard merely to obtain a passing result.

For blocked checks give the revision, missing capability, exact safe step, expected result, evidence to return and residual risk. A blocked mandatory check blocks the stage it governs.

## 6. Review and publish

Implementation alone leaves work local. A request to open a pull request (PR) authorizes the necessary task-branch publication and PR, leaving it open. An explicit “land it” or equivalent request covers the agreed task branch, PR, merge and verified cleanup in the identified targets.

Honor narrower limits and stricter approvals. Clarify uncertain scope before consequential action.

### Review the change

Before each commit refresh and independently verify the base. Review the entire proposed change against it, including new files and staged and unstaged differences. Stage only intended paths and inspect the staged diff. Stop on unexpected changes. Keep commits reviewable.

For consequential work do a separate adversarial pass tracing a failure through recovery and asking what tests might miss. Seek independent review when available and authorized. Distinguish it from self-review.

### Memory-only updates

**Memory-only updates require no PR under this workflow.** This exception applies only when the entire outgoing change records project memory, such as decisions already made, observed outcomes, open risks or evidence links.

Classify by content regardless of filename. Changes to instructions, specifications, procedures, implementation, tests, configuration or automation always follow the PR path, including mixed changes. Keep related memory with the implementation. Never split a change to evade review.

With explicit or standing publication authority for that project and permission under repository controls, commit directly on the verified default branch and push by fast-forward only. Check the full outgoing diff and commit range for unrelated work. Reverify governance before commit and push.

Stop if the base moves or controls block the update. Preserve local work, verify the remote commit after success and report the outcome. This exception grants no new authority.

### Pull requests

Publish all other repository changes through a PR into the verified default branch unless an explicitly authorized target branch is required. Push only the dedicated task branch. Open or reuse the matching PR.

Review the published diff, record findings and checks, and resolve feedback within scope. Verify all expected and required checks succeeded for the reviewed head, approvals are satisfied and no blocking feedback remains.

Monitor pending checks through completion. Block landing on failed, missing or skipped expected checks. After corrections or a changed base or head, repeat affected checks and review against the current revisions before landing.

## 7. Land and clean up

For GitHub repositories verify automatic deletion of merged branches at setup, source change, activation, implementation startup and health review. Report disabled or unknown settings. Require it before landing. Settings changes require Owner authorization.

Reconfirm the reviewed head and base immediately before merge. Use GitHub **Rebase and merge** for the verified PR head. If unavailable, stop unless the Owner explicitly selects another permitted method. Never fall back to a direct push. For other hosts require an approved equivalent procedure before landing.

Confirm the merged PR, intended base and original reviewed head. Verify the resulting change on the remote target, accounting for rewritten commit IDs.

Check automatic branch deletion. If the branch remains, delete only the dedicated same-repository task branch using a lease requiring the exact reviewed tip. Never delete a default, protected, shared or changed branch.

Fetch with pruning. Fast-forward the local default branch when safe. Delete the local task branch only when its tip matches the reviewed head and all work is preserved. If safe deletion refuses solely because rebase rewrote commit IDs, force-delete only that verified local branch.

Verify both outcomes and report retained or unverified branches.

## 8. Deploy and recover

Require explicit authority for the intended environment and action. Identify the running revision, service owner, reviewed artifacts, versions, sanitized configuration and dependencies. Check capacity, backups and a viable restore path. Stop if recovery cannot be established.

Verify compatibility in both directions for mixed versions or arrange a coordinated switch to matching versions.

Wait for a safe idle state and preserve in-flight work. Follow the project’s operating steps. Check health, a representative end-to-end journey, saved results, repeat operation and required physical acceptance.

Tag or release only after acceptance and authorization.

On failure contain impact, preserve private diagnostics and partial data, and follow the authorized recovery procedure. Restore the known-good revision and matching configuration when safe and approved. Repeat acceptance before resuming use. Report unresolved impact.

## 9. Reassess and report

### Assess development practice

Establish a baseline during authorized setup. On reassessment compare representative work since the baseline or last assessment with a fresh adoption.

Examine defects, Owner interventions, repeated effort, resource costs, verification coverage, documentation accuracy and continuity. Identify gaps before claiming trends.

Trace one representative task from intent through implementation, failure, recovery and tests. For a new project trace the first planned task.

### Review maintainability and fresh-session readiness

Assess whether a fresh authorized human or Agent can discover the project’s purpose, specification, architecture, decisions, current risks, implementation, verification commands and delivery requirements without prior conversation or external project memory.

Check whether a newcomer can understand the main user journeys from the specification and follow them through implementation and verification.

Check for conflicting instructions, duplicated knowledge, stale references, obsolete procedures, orphaned files, unused tooling, unnecessary dependencies and excessive context requirements. Compare documentation with actual behavior and available evidence.

Review the effectiveness and maintenance cost of automated safeguards. Identify important constraints that remain difficult to observe, verify or enforce.

Distinguish valuable historical evidence from obsolete active guidance. Identify knowledge that should be consolidated, corrected, preserved or retired. Verify equivalent coverage before recommending removal.

### Recommend improvements

Rank improvements by impact, risk and effort. Explain the purpose of inherited practices, retained exceptions and how to verify each recommendation.

Recommend the smallest effective correction. Avoid adding processes solely to demonstrate compliance.

When separately authorized, record date, governance revision, project revision, comparison range, findings and gaps in existing project records.

### Report outcomes

Report the result first. Scale detail to the work.

For substantial delivery include affected files, diff summary, commands, results, user impact, assumptions, risks, unresolved checks and required action. Identify governance and project revisions.

Separate static inspection, automated checks, builds, simulations, hosted runs, interactive use and physical evidence.

Distinguish proposed, local, published, merged and deployed states per target, with verified references and recovery status where applicable.
