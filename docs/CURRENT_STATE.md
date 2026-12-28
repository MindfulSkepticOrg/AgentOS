# Current state

## Review baseline

The working proposal is on [proposal/portable-governance](https://github.com/dustinkerstein/AgentOSGovernance/tree/proposal/portable-governance). The last verified upstream release was [v2.0.0](https://github.com/MindfulSkepticOrg/AgentOSGovernance/tree/v2.0.0) at `04e54c70`. The [software safeguards revision](https://github.com/dustinkerstein/AgentOSGovernance/commit/e89feff008061af98da34787f85e27c48bcbb97827eac7ad92af59491ae38238) preceded this documentation change. Recheck live revisions when resuming.

## Open work

| Topic | Evidence gap or next check |
|---|---|
| Owner review | The proposal awaits adoption. The Human Mandates file is a blank template awaiting independent Owner authorship. |
| Client migration | AgentOS, DualCam and promptsMigration last referenced the older numbered filenames. Check their current entry points and the AgentOS verifier before rollout. |
| Codex deployment | Compare saved personalization with the [candidate block](DEVELOPMENT.md#candidate-codex-global-instructions). Verify effective loading, access and failure handling in clean and resumed sessions. |
| Shared memory | No dedicated destination or standing write scope has been confirmed. Test correction, contention and recovery only after designation. |
| Optional skills | The original 12 were listed by an isolated Codex CLI at repository and user scope. Confirm discovery, duplicate names and behavior in each intended client before relying on them. No live personal installation or save test has been performed. |
| Recurring work | The new skill and revised coordination procedures await client testing. No live delegation or schedule is supplied. Verify upstream access, reply attribution, scheduled tool access, board fallback, usage controls and overlap handling in the [pilot](DEVELOPMENT.md#recurring-work). |
| Other clients and automation | Verify each client separately. Independent unattended publication checks remain unproven. |

## Deferred by the Owner

**Circular authority during governance development.** Which rules apply when an agent is evaluating changes to the rules for its own work? The following options are for discussion only. No change to agent permissions or instructions has been approved here.

**Owner’s proposal.** Put a short, visible restriction in the root [AGENTS.md](../AGENTS.md). An agent could suggest a change to its own instructions, but would need explicit human approval before editing, replacing, deleting or moving that file, even on the fork. General authorization to work on governance would not imply permission to change this restriction.

**Why this may be enough.** The Owner expects to spot changes to a single named file in the PR’s changed-file list. With agent access to upstream limited to reads and the Owner personally reviewing and merging the final diff, an unexpected edit can be rejected before adoption. Verify those access limits and the final PR head before relying on this safeguard.

**Remaining risk.** A rule in an editable file cannot enforce itself. For example, a proposed change might remove the approval requirement. A fresh Codex session opened on that fork could load the changed instructions before the Owner sees the PR. A new `AGENTS.override.md` or nested `AGENTS.md` could also change effective instructions without touching the root file.

**Assessment for later review.** The fork and manual merge make a proportionate starting point for protecting upstream. If the Owner also wants protection during work on the fork, consider keeping the approval requirement in Owner-controlled global instructions as well. Review changes to instruction files and their discovery settings together. Test a fresh session on a disposable branch with a conflicting override before deciding whether any additional enforcement is warranted.

## Evidence limits

Eight earlier disposable Git exercises covered stale reads, safe refresh, conflicting local files, interrupted work, concurrent publication, rejected pushes, lost acknowledgements and narrow clones. They established Git behavior only. See [connection verification](DEVELOPMENT.md#verification-record) for the separate upstream read test.
