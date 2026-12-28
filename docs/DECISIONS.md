# Design decisions

“Accepted” records an Owner-approved design choice for this project. “Proposed” identifies an option awaiting adoption or validation. Git records the chronology.

## Accepted · Maintain governance as a project

The Owner requested continuity across governance development sessions using the same structure as software products. Use the root README for people, AGENTS.md for maintainers and focused records under `docs/`. The previous `IMPLEMENTATIONS.md` moved into [Development](DEVELOPMENT.md) to keep one setup reference. Separate platform guides can wait until several implementations need them.

## Accepted · Preserve independent human authorship

Mandate wording and amendments require independent human authorship. The Owner chose an unordered format so position and date do not imply priority. Approval of ordinary AI-assisted work carries a different meaning from independent authorship.

## Accepted · Keep established project documentation defaults

The Owner retained required entry points and a consistent default project structure because predictable locations improve discovery across independent sessions. Small projects may combine supporting records where responsibilities remain clear.

## Accepted · Restore repository freshness and delivery safeguards

Review of the first consolidation exposed a gap between a general request to verify state and the evidence needed to detect a stale Cloud checkout. The follow-up restored explicit checks, review, recovery and integration requirements. Future simplification should be assessed against concrete failure cases.

## Proposed · Select documents by name and applicability

The numbered release required every assignment to load software procedures. Named files and explicit discovery reduce that cost and remove filename ordering as a dependency. Existing readers require migration. Readers must honor the approved pin. See [rollout](DEVELOPMENT.md#owner-controlled-rollout).

## Accepted · Separate distribution from adoption

Keep the framework independent of individual deployments. Human Mandates stay at framework level. Owners select an immutable upstream revision and retain control of upgrades. A private instance can combine configuration and reusable memory provided note writers cannot change authority. A placeholder mandate file is ineligible for activation.

## Proposed · Keep portable records at their source

Git-backed Markdown lets the Owner inspect and move records without reconstructing a provider’s index. Product-specific facts stay aligned with code. A private shared store can hold reusable knowledge. Defer specialized services until repeated retrieval failures justify their cost and access requirements.

## Accepted · Bring over the twelve skills as Markdown only

The Owner requested the AgentOS skills without scripts. The source set supplied the names and task coverage. Keep one copy under the [Codex repository discovery path](../.agents/skills/). A client can install reviewed copies for use across projects.

The audit uses available evidence and memory maintenance uses the destination’s authorized workflow. These procedures cannot enforce checks mechanically or publish unattended. No role files, fixed registry, scheduled workflows or custom publisher are required.

## Proposed · Run bounded cycles under standing delegation

Use one procedure for recurring project work with additional safeguards for software. Keep permissions in an Owner-controlled source and task state in existing trackers. This permits fresh sessions and provider changes without a permanent coordinator. A portfolio board improves visibility but may be unavailable to scheduled clients. Depend on it only for fields those clients can verify. Defer parallel writers and unattended publication until independent controls pass the [pilot checks](DEVELOPMENT.md#recurring-work).

## Accepted · One distribution with two trusted sources

The Owner selected a single template. Install a full upstream commit URL and a separate private instance URL outside agent control. This supersedes storing the effective governance pin in the instance. Bind skills and schema support to the same commit. Shared project requirements apply to the framework itself. Software retains its existing documentation defaults. Small personal projects can use one owning record.

## Proposed · Limit template PRs to the portable guide

A whole-tree merge can overwrite customization or introduce unexpected paths. Compare the guide against a locally accepted baseline and independently check the exact outgoing tree. Preserve private paths and require human review. Updates to the updater or governance stay manual. Hosted isolation and review enforcement require installation-specific evidence.
