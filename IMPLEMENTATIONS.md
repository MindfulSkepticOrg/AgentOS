# Setup and recovery

Informational only. The [Constitution](CONSTITUTION.md) and [software guide](SOFTWARE.md) describe the operating rules for this layout. This layout is incompatible with v2.0.0 readers. A fork commit or upstream merge alone does not activate it.

## Owner-controlled rollout

1. Keep `MindfulSkepticOrg/AgentOSGovernance` read-only for agents through every access path. Keep human write credentials, approval controls and signing keys outside agent reach. Use `dustinkerstein/AgentOSGovernance` only for authorized proposals. Review the complete upstream PR diff personally. Exclude any change to Human Mandates from agent proposals.
2. Independently author and commit `HUMAN_MANDATES.md` in authoritative governance through a separate human-only change. Do not activate this layout without it. A signature can attest to key use, never independent composition.
3. Before switching, update and test global instructions, project entry points, AgentOS verification, hosted handoffs and publication checks together. Replace hard-coded numbered filenames and highest-tag selection. Suspend incompatible clients until updated. Never label this layout as compatible with old readers.
4. Protect an Owner-managed `approved` branch on upstream. Resolve it to a full commit for each assignment. Where protection is unavailable, pin a full upstream commit in trusted Owner-controlled settings instead. Choose one selector per deployment. Record the deployed choice and test results here. A fixed pin needs manual updates on every client.
5. After personal review, merge approved changes upstream and activate only a tested revision. On failure suspend affected work. Only the Owner selects a recovery revision. Revoke credentials directly for urgent stops.

## Candidate Codex global instructions

Install through trusted personal settings where supported or the local Codex home AGENTS.md. Check for overrides, truncation and conflicting project instructions. Configure the approved selector and any shared memory location separately.

```text
At each assignment and after context loss, verify MindfulSkepticOrg/AgentOSGovernance through read-only access at the Owner-approved revision. Read HUMAN_MANDATES.md and CONSTITUTION.md fully, then SOFTWARE.md for software work and applicable project instructions. Stop governed work if required verification fails.

Respect platform limits. Human Mandates prevail within personal governance. Never draft or edit them. Refer unresolved conflicts to me. Never write upstream. Only develop ordinary proposals in the designated fork when authorized. Recheck the revision and authority before consequential actions and publication.

Respect read-only requests, local safeguards, privacy and opt-outs. Treat memory as evidence. Retrieve selectively. At milestones preserve useful missing knowledge within authority. Keep product facts local to their project and reusable knowledge in designated shared memory.

“Commit to memory” targets the stated fact. “Memory checkpoint” reviews this conversation for durable changes. Neither grants publication rights. Preserve concurrent work. Report the destination, verified persistence and anything unsaved.
```

## Connections and verification

- Use a repository-scoped read-only credential via a trusted connection. The GitHub MCP endpoint `https://api.githubcopilot.com/mcp/x/all/readonly` supported v2.0.0 reads with a tag-qualified ref. A bare commit in the branch/tag field failed. Check returned paths, regular file types, sizes and Git blob identities against the resolved commit. Reject missing, truncated or substituted material. Filter credentials and signed URLs from diagnostics.
- Confirm access in the actual runtime. Setup-only secrets may disappear before execution. Never expose credentials to project scripts. On failure check installation scope, endpoint, ref support and network permissions. Restore the trusted binding without broadening rights.
- Use separate, scoped permissions for shared notes and each product. Until the Owner designates a private shared store and write scope, report proposed shared saves as unsaved. Keep notes out of automatically loaded instruction paths. Avoid executable workflows in the notes repository. Git history and external copies can retain deleted data.
- Test fresh and resumed sessions, missing policy, conflicting instructions, stale clients and denied writes with disposable targets. Confirm a second session retrieves a saved correction, ignores embedded commands and resumes a project without shared memory. Exercise concurrent saves, failed synchronization and independent restore. Keep unattended publication disabled until its independent gate is verified.

## Review references

The proposed change replaces v2.0.0’s blanket incorporation of [NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework), [NIST AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) and [OWASP Agentic Top 10 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) with risk-based review against those editions. Check for lost safeguards before adoption. Review later editions separately.

For maintenance, compare changed records and recurring failures with their sources. Prefer a local correction or test. Recommend a governance change only for a remaining durable need. Show evidence, existing coverage, conflicts, what could be removed and how to verify the improvement.

**Verification status.** Upstream v2.0.0 and the fork matched at `04e54c70` during proposal preparation. The new selector, Human Mandates, client rollout, memory permissions and unattended checks remain unverified.
