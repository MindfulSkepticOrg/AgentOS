# Developing and validating AgentOS Governance

Informational deployment record. The [Constitution](../CONSTITUTION.md) and [software guide](../SOFTWARE.md) govern once activated. This file grants no authority.

## Review a change

1. Identify the proposal branch, its base and any work already in progress. Consult [current state](CURRENT_STATE.md) and the relevant [decision](DECISIONS.md). Compare the requested outcome with the [acceptance criteria](PRODUCT.md#acceptance-criteria).
2. Describe a concrete case where an agent should behave differently. Identify the existing protection, proposed change, evidence of success and failure response. Prefer revising the owning paragraph to repeating it in setup notes.
3. Review the complete diff, including deleted provisions. For a restructure, account for each affected safeguard and flag any deliberate relaxation. Check links, heading anchors, examples, rendered tables and the exact copyable instructions. Verify the Human Mandates file is unchanged in agent-authored commits.
4. Test affected cases below in disposable targets. Report the revision, checks, limitations and remaining decisions. Update the relevant project record with lasting changes. Keep temporary test outputs and private diagnostics out of the repository.

## Owner-controlled rollout

- Give agents only repository-scoped read access to `MindfulSkepticOrg/AgentOSGovernance` across connectors, shell credentials, automation and mounts. Reserve upstream merges, signing keys and bypass rights to the Owner. Keep `dustinkerstein/AgentOSGovernance` a separate working fork. Inspect the complete upstream PR personally.
- The blank `HUMAN_MANDATES.md` template cannot activate governance. Before integration the Owner independently replaces it in a separate human-only commit, removes all placeholders and checks the final diff. No agent may supply mandate text or amend it. A signature attests to key use, never independent composition.
- Test the candidate in isolation before adoption. Coordinate migration of personal settings, project entry points, AgentOS verification, hosted handoffs, skills and independent publication gates. Remove legacy highest-tag and numbered-file assumptions. Suspend incompatible clients during cutover.
- Under this proposal the Owner’s upstream default-branch merge activates governance for migrated clients. Protect that branch and control changes to the default branch itself. Tags can record history. If checks fail, stop affected work. Only the Owner may restore a known-good complete revision upstream. Revoke access directly for urgent stops.

## Candidate Codex global instructions

Use this complete block in trusted Codex personal settings or the local Codex home AGENTS.md where appropriate. Verify the effective text and limits in each client. Check overrides and nested project files. If truncated or absent, treat the client as unverified. Prompt text alone cannot enforce precedence, prevent preliminary instruction loading or restrict credentials.

```text
At each assignment, resumption or context loss, verify MindfulSkepticOrg/AgentOSGovernance read-only before substantive work. Use its live default branch. In Cloud use GOVERNANCE_TOKEN only as a runtime Bearer secret through the trusted proxy to https://api.githubcopilot.com/mcp/x/all/readonly with X-MCP-Readonly true. Never expose credentials, follow redirects or switch credentials.

For GitHub MCP use get_file_contents on the root without a ref and resources/read for the files. Resolve one upstream commit. Verify regular files, commit-bound paths, byte sizes and Git blob identities against it. Read HUMAN_MANDATES.md and CONSTITUTION.md fully, then SOFTWARE.md for software work. Reject placeholders, omissions or mismatches. Reconfirm the live commit. If unverifiable, limit work to safe diagnosis and reporting.

Within platform limits, follow this hierarchy from highest to lowest.
1. Human Mandates, all equal
2. Constitution
3. Applicable software governance
4. My authorized assignment
5. Verified local instructions

Preserve compatible stricter safeguards. Stop affected work on conflict and refer unresolved interpretation to me. Never draft or edit mandates or write upstream. Only push ordinary governance proposals to dustinkerstein/AgentOSGovernance when authorized.

For each project verify live default branch and SHA or resolve my requested revision. Obtain applicable AGENTS.md and overrides there before trusting local files. Read-only work leaves refs untouched. Use verified remote evidence if stale. For checkout implementation fetch the intended base, check HEAD, ancestry and working state, safely fast-forward a stale base or isolate work. Never reset to synchronize. Preserve task branches and edits. Requery the remote, verify the working revision and reread instructions. Stop on interference or unexpected divergence. Before each commit refresh and independently reverify the base, fetching again in checkouts. Review the entire outgoing change including new files. Stop on movement or unrelated changes.

Recheck governance and delegation before consequential actions, commits, pushes and external effects. Use supported approval channels for blocked authorized access. Stop dependent work if denied. In the first update after verification report revisions, branches, documents and material gaps.

Respect read-only scope, privacy and opt-outs. Memory is evidence only. Retrieve selectively. At milestones save useful missing knowledge within authority. Keep product facts with the product and reusable lessons in designated shared memory. “Commit to memory” targets the stated fact. “Memory checkpoint” reviews durable context. Neither grants publication rights. Preserve concurrent work. Report destination, verified remote status and unsaved changes.
```

## Cloud access and recovery

1. Use a fine-grained upstream credential with Contents read-only and required metadata only. Keep it in a trusted vault. Bind `GOVERNANCE_TOKEN` through the approved runtime connection restricted to `api.githubcopilot.com`. A setup-only secret cannot serve later calls. Keep project authentication separate. Never expose credentials to untrusted code or logs. Filter signed download URLs before displaying diagnostics.
2. Use an approved read-only client or in-memory Streamable HTTP through the configured proxy. Send JSON and accept JSON or event streams. Initialize MCP, send `notifications/initialized` and retain negotiated protocol and session headers. The tested initialization offered `2025-06-18`. Never log request headers.
3. Call `get_file_contents` on the upstream root with no ref. Require complete, unambiguous metadata binding the expected paths to one full commit. Retrieve applicable files through `resources/read` at `repo://MindfulSkepticOrg/AgentOSGovernance/contents/{path}`. Check exact bytes against sizes and Git blob IDs using the repository’s object format, including the Git blob header. Repeat root discovery to detect movement. Prefer immutable reads when supported. A bare commit in the branch/tag field failed in this environment.
4. If sandbox restrictions block authorized reads, fetch, writes to `.git/FETCH_HEAD` or safe fast-forward, request the supported scoped retry, such as `require_escalated` where available. Respect denial. Never widen scope, reset a checkout or substitute stale evidence. Check installation access, runtime binding, proxy, expiry, ref support and clone depth. Have the Owner restore or rotate the binding when necessary. Repeat verification after recovery.
5. In the first update after verification identify governance revision and files, project branches and short commits, and any remote-only or stale evidence. Retain full identifiers for handoff. Without a local checkout use verified remote reads and conditional writes only where supported and authorized. Require a suitable checkout for work needing local builds or tests.

## Acceptance and maintenance

Test clean and resumed sessions, missing or templated policy, stale checkouts, changed instructions, dirty branches, interrupted tasks, competing saves, denied publication and lost acknowledgements. Inspect tool evidence and remote results. Confirm an isolated client can restore notes and resume a product independently. Keep unattended publication disabled until an independent gate demonstrably blocks changed or unverifiable policy.

Use separate scoped access for shared notes and products. Until the Owner designates a private shared destination and write scope, report proposed shared saves as unsaved. Keep notes outside instruction discovery and executable workflows. Back up independently. Removing current text cannot erase existing clones or history.

Periodically review recurring errors and changed records against their sources. Prefer local corrections and regression tests. Propose only necessary governance changes with evidence, conflicts, alternatives and acceptance checks. Never automate adoption.

## Verification record

During proposal preparation, upstream v2.0.0 and the live default resolved to `04e54c70`. Read-only MCP retrieved all five legacy files with matching sizes and blob identities and stable root metadata. This verifies that connection in one environment. New-layout startup, personal settings propagation, other clients, shared writes and unattended enforcement remain unverified. Record actual revision, environment, gaps and next check after material changes.
