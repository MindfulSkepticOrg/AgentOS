# Design decisions

“Accepted” records an Owner-approved design choice for this project. “Proposed” identifies an option awaiting adoption or validation. Git records the chronology.

## Accepted · Maintain governance as a project

The Owner requested continuity across governance development sessions using the same structure as software products. Use the root README for people, AGENTS.md for maintainers and focused records under `docs/`. The previous `IMPLEMENTATIONS.md` moved into [Development](DEVELOPMENT.md) to keep one setup reference. Separate platform guides can wait until several implementations need them.

## Accepted · Preserve independent human authorship

The Owner reserved all mandate wording and amendments for personal authorship. The Owner chose an unordered format so position and date do not imply priority. Approval of ordinary AI-assisted work carries a different meaning from independent authorship.

## Accepted · Keep established project documentation defaults

The Owner retained required entry points and a consistent default project structure because predictable locations improve discovery across independent sessions. Small projects may combine supporting records where responsibilities remain clear.

## Accepted · Restore repository freshness and delivery safeguards

Review of the [first consolidation](https://github.com/dustinkerstein/AgentOSGovernance/commit/3bd8efa568b8f3925e9fdb5f05a79fc41b9e4412fd4f49767c9ed3445a26b158) exposed a gap between a general request to verify state and the evidence needed to detect a stale Cloud checkout. The [follow-up](https://github.com/dustinkerstein/AgentOSGovernance/commit/e89feff008061af98da34787f85e27c48bcbb97827eac7ad92af59491ae38238) restored explicit checks, review, recovery and integration requirements. Future simplification should be assessed against concrete failure cases.

## Proposed · Select documents by name and applicability

The numbered release required every assignment to load software procedures. Named files and explicit discovery reduce that cost and remove filename ordering as a dependency. Existing readers require migration. Default-branch activation also changes when a revision takes effect. See [rollout](DEVELOPMENT.md#owner-controlled-rollout).

## Proposed · Keep portable records at their source

Git-backed Markdown lets the Owner inspect and move records without reconstructing a provider’s index. Product-specific facts stay aligned with code. A private shared store can hold reusable knowledge. Defer specialized services until repeated retrieval failures justify their cost and access requirements.

## Accepted · Bring over the twelve skills as Markdown only

The Owner requested the AgentOS skills without scripts. The [source set](https://github.com/dustinkerstein/AgentOS/tree/cddfbe1f070c55389244679720900728b3f4c87b4b8d4c4b67f556303f65a468/.agents/skills) supplied the names and task coverage. Keep one copy under the [Codex repository discovery path](../.agents/skills/). A client can install reviewed copies for use across projects.

The audit uses available evidence and memory maintenance uses the destination’s authorized workflow. These procedures cannot enforce checks mechanically or publish unattended. No role files, fixed registry, scheduled workflows or custom publisher are required.

## Proposed · Run bounded cycles under standing delegation

Use one procedure for recurring project work with additional safeguards for software. Keep permissions in an Owner-controlled source and task state in existing trackers. This permits fresh sessions and provider changes without a permanent coordinator. A portfolio board improves visibility but may be unavailable to scheduled clients. Depend on it only for fields those clients can verify. Defer parallel writers and unattended publication until independent controls pass the [pilot checks](DEVELOPMENT.md#recurring-work).
