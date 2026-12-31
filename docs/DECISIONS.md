# Design decisions

“Accepted” records an Owner-approved design choice for this project. “Proposed” identifies an option awaiting adoption or validation. Implemented describes what exists in source. See [verification evidence](evidence/BASELINE.md) for observed behavior and [current state](CURRENT_STATE.md) for remaining work. Release and installation adoption require separate evidence.

Dates below are commit dates in the development history. Exact approval dates are unknown unless separately recorded. In an independent template copy, these commits may be absent. The rationale below travels with the files.

## Accepted · Maintain governance as a project

2026-12-27 · Recorded in `f6bdb00`. The single Codex startup block moved from the development guide to [clients/CODEX.md](../clients/CODEX.md) in `0146670` to avoid maintaining separate copies.

The Owner requested continuity across governance development sessions using the same structure as software products. Use the root README for people, AGENTS.md for maintainers and focused records under `docs/`. The previous `IMPLEMENTATIONS.md` moved into [Development](DEVELOPMENT.md) to keep one setup reference. Separate platform guides can wait until several implementations need them.

## Accepted · Preserve independent human authorship

2026-12-27 · Template introduced in `b2a3584`, renamed in `625d953` and decision recorded in `f6bdb00`. The template alone grants no authority.

Mandate wording and amendments require independent human authorship. The Owner chose an unordered format so position and date do not imply priority. Approval of ordinary AI-assisted work carries a different meaning from independent authorship.

## Accepted · Keep established project documentation defaults

2026-12-27 · Recorded in `f6bdb00`. Extended to general projects in `e3265bd` on 2026-12-28 while retaining the [software defaults](../governance/SOFTWARE.md#required-project-documentation).

The Owner retained required entry points and a consistent default project structure because predictable locations improve discovery across independent sessions. Small projects may combine supporting records where responsibilities remain clear.

## Accepted · Restore repository freshness and delivery safeguards

2026-12-27 · `37cd668` corrected the simplification in `1571ed6`. See the [historical checks](evidence/BASELINE.md#historical-evidence).

Review of the first consolidation exposed a gap between a general request to verify state and the evidence needed to detect a stale Cloud checkout. The follow-up restored explicit checks, review, recovery and integration requirements. Future simplification should be assessed against concrete failure cases.

## Proposed · Select documents by name and applicability

2026-12-27 · Implemented in `1571ed6` and recorded as proposed in `f6bdb00`. Verify applicable file selection and absence of legacy readers in each client.

The numbered release required every assignment to load software procedures. Named files and explicit discovery reduce that cost and remove filename ordering as a dependency. Existing readers require migration. Readers must honor the approved pin. See [rollout](DEVELOPMENT.md#owner-controlled-rollout).

## Accepted · Separate distribution from adoption

2026-12-27 · `0aeee46` replaced highest-stable-tag selection (`04e54c7`) and the later live-default-branch model (`37cd668`). Either could silently change authority. The subsequent template decision below moved control of the pin out of the instance.

Keep the framework independent of individual deployments. Human Mandates stay at framework level. Owners select an immutable upstream revision and retain control of upgrades. A private instance can combine configuration and reusable memory provided note writers cannot change authority. The original rule excluded placeholder files from activation.

## Proposed · Allow zero mandates

The unchanged distribution template explicitly represents zero mandates. Its raw digest distinguishes it from damage or incomplete edits without modifying the human-only file. Review any transition to or from zero as a governance change. Existing pins retain their original rules.

## Proposed · Make branch protection optional in all modes

Requiring host branch rules can prevent otherwise authorized work. Without them, writers may be able to bypass review or change configuration directly. Check effective access and keep binding controls outside agent control. Require separate authorization for writes and independent gates for unattended publication. Honor any branch rules the Owner or project has enabled.

## Proposed · Keep private records free of framework instructions

Template sync preserves all of `user/`. Instructions bundled there can outlive the policy that introduced them. Keep field meanings in the pinned Constitution and setup procedures in framework documentation. Existing installations retain their records and any legacy text for [Owner review](TEMPLATE.md#existing-installations).

## Proposed · Let Owners opt into automatic interactive memory saves

Requiring file-level enforcement excluded otherwise usable private repositories. The Owner can accept the risk of a repository-wide writer for routine interactive saves. This relaxes the earlier technical isolation requirement for instance files only. An erroneous or compromised writer could alter configuration or instructions. Reviewing the outgoing changes and verifying publication can detect mistakes but cannot enforce the boundary. Prefer narrower access where available. Revoke write access directly if integrity is uncertain.

Keep topic files stable so corrections are easy to find and unrelated material stays out of context. Review broad reorganizations separately. Unattended publication retains its independent gate.

## Proposed · Keep portable records at their source

2026-12-27 · Proposed in `f6bdb00`. The scaffold in `e3265bd` supports this approach. Verify retrieval, correction and restoration in independent clients.

Git-backed Markdown lets the Owner inspect and move records without reconstructing a provider’s index. Product-specific facts stay aligned with code. A private shared store can hold reusable knowledge. Defer specialized services until repeated retrieval failures justify their cost and access requirements.

## Accepted · Bring over the twelve skills as Markdown only

2026-12-27 · Implemented in `21ac379`. The thirteenth skill arrived separately in `644a20e`.

The Owner requested the AgentOS skills without scripts. The source set supplied the names and task coverage. Keep one copy under the [Codex repository discovery path](../.agents/skills/). A client can install reviewed copies for use across projects.

The audit uses available evidence and memory maintenance uses the destination’s authorized workflow. These procedures cannot enforce checks mechanically or publish unattended. No role files, fixed registry, scheduled workflows or custom publisher are required.

## Proposed · Run bounded cycles under standing delegation

2026-12-27 · Procedure implemented in `644a20e`. The operational pilot remains open.

Use one procedure for recurring project work with additional safeguards for software. Keep permissions in an Owner-controlled source and task state in existing trackers. This permits fresh sessions and provider changes without a permanent coordinator. A portfolio board improves visibility but may be unavailable to scheduled clients. Depend on it only for fields those clients can verify. Defer parallel writers and unattended publication until independent controls pass the [pilot checks](DEVELOPMENT.md#recurring-work).

## Accepted · One distribution with two trusted sources

2026-12-28 · Implemented in `e3265bd` (development PR #2). A writable instance could otherwise redirect an agent to a different governing revision. The trusted client now binds both sources independently.

The Owner selected a single template. Install a full upstream commit URL and a separate private instance URL outside agent control. This supersedes storing the effective governance pin in the instance. Bind skills and schema support to the same commit. Shared project requirements apply to the framework itself. Software retains its existing documentation defaults. Small personal projects can use one owning record.

## Superseded · Limit template PRs to the portable guide

2026-12-28 · Implemented in `e3265bd` (development PR #2). See [offline results and limits](evidence/BASELINE.md#unified-template).

A whole-tree merge can overwrite customization or introduce unexpected paths. Compare the guide against a locally accepted baseline and independently check the exact outgoing tree. Preserve private paths and require human review. Updates to the updater or governance stay manual. Hosted isolation and review enforcement require installation-specific evidence.

## Framework updates

Keep all personal records under `user/`. Discover new framework paths from the release tree. Compare both trees with a locally accepted baseline, preserve local changes and verify every proposed leaf. Keep reviewer policy local. Include workflow changes in the same review PR as other framework changes. Broader proposals require explicit opt-in. See [template updates](SYNC.md).

## Instruction integrity

2026-12-27 · Deferred by the Owner in `8e949f5`. The proposal was to require explicit human approval before editing, moving, deleting or replacing the root `AGENTS.md`, even on the development fork. A visible rule and manual review would help a human notice changes. An editable rule cannot enforce itself, and a new session might load a changed file before review.

Evaluate independent client controls alongside upstream read-only access and human review of the final head. Test nested instructions, `AGENTS.override.md`, competing skills and discovery configuration on a disposable branch. Verify which instructions load before governance verification and whether unapproved changes can influence actions. Record the result before choosing a control.
