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
| Other clients and automation | Verify each client separately. Independent unattended publication checks remain unproven. |

## Deferred by the Owner

**Circular authority during governance development.** Which rules apply when an agent is evaluating changes to the rules for its own work? The Owner requested an explanation before implementation. Revisit with a concrete example of conflicting instructions. No resolution has been selected.

## Evidence limits

Eight earlier disposable Git exercises covered stale reads, safe refresh, conflicting local files, interrupted work, concurrent publication, rejected pushes, lost acknowledgements and narrow clones. They established Git behavior only. See [connection verification](DEVELOPMENT.md#verification-record) for the separate upstream read test.
