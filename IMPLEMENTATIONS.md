# Implementations

Informational setup and recovery record. This file grants no authority and is outside the numbered release instructions. Each platform needs its own trusted startup setting, authorized read access and an execution context capable of verification. Never put credentials in this file.

## OpenAI Codex

**Target configuration, pending deployment and clean-session tests.** The Owner maintains the text below in Settings → Personalization → Custom instructions → Codex. Compare the saved text with this block after each change, checking for truncation. Use the identical text in each supported context where account settings do not propagate. Do not rely on a project checkout for startup.

### IMP-1 Global instructions

```text
CX-1. Apply these instructions to every Codex chat and assignment, including follow-ups and work without a project. Before substantive work verify MindfulSkepticOrg/AgentOSGovernance directly. No AgentOS checkout, local reader or project script.

CX-2. Use GOVERNANCE_TOKEN as a runtime Bearer secret only for https://api.githubcopilot.com/mcp/x/all/readonly through the configured HTTPS proxy. Never reveal or persist it, follow redirects, broaden access or switch credentials. Use Streamable HTTP MCP, X-MCP-Readonly true, JSON and event-stream responses. Initialize (2025-06-18), send notifications/initialized and retain session and protocol headers. Use available tools or ephemeral in-memory requests. If sandboxed, follow CX-5.

CX-3. Page through list_tags. Select the highest numeric stable vX.Y.Z (no suffix or leading zeros), resolve to the full commit. Use get_file_contents for the complete root and resources/read for full text at that revision. Verify regular files, commit-bound paths, byte sizes and Git blob hashes. Require 00-CONSTITUTION.md, 10-GENERAL-OPERATIONS.md, 20-SOFTWARE-MANDATES.md and 30-DEVELOPMENT-WORKFLOW.md. Read every numbered file in numeric order, including supplements. Reject duplicate numbers, missing documents, truncation or substitution. Check headers, repeat live selection and complete General Operations §1, including rechecks before each write or push. Apply the Constitution and General Operations universally and the software rules to software work. Stop substantive work on failure. No cached fallback.

CX-4. For each project repository, query the live default branch and SHA unless I specify a revision. Resolve explicit revisions to commits. Obtain applicable AGENTS.md files at the verified commit before trusting local files. Follow Workflow §2. For read-only work leave refs untouched and use verified remote evidence if stale. Stop if reliable evidence is unavailable. For implementation fetch, check branch, ancestry and working state, then git merge --ff-only to the verified commit when safe. Preserve task branches, commits and changes. Never reset, discard or overwrite work to synchronize. Requery independently, verify HEAD against the intended base or fixed commit, account for authorized task branches and reread instructions. Stop on divergence, interference or failed verification. Before committing fetch again, independently verify the base and review the full diff including new files. Stop on movement or unrelated changes.

CX-5. If sandbox restrictions block authorized access, fetch, .git/FETCH_HEAD or safe fast-forward, retry with sandbox_permissions "require_escalated" when available. Stop if required access is denied or unavailable. In the first update after verification report governance tag, short SHA, filenames and applicable project branches and short SHAs. Flag stale or remote-only evidence. Keep replies concise.
```

### IMP-2 Provision and recover

1. Use a fine-grained GitHub PAT scoped to the governance repository alone, Contents read-only plus required metadata. Store it in the authorized vault. Bind `GOVERNANCE_TOKEN` as a runtime network secret in each trusted environment. Limit this connection to `api.githubcopilot.com`. A setup-only secret cannot serve later requests. Keep ordinary project authentication separate. Review other consumers before changing existing bindings. Rotate before expiry.
2. For GitHub MCP use JSON-RPC POST with Content-Type application/json and Accept application/json, text/event-stream. Preserve Mcp-Session-Id if issued and the negotiated MCP-Protocol-Version. Use tools/call with owner and repo. Page list_tags using page and perPage. Inspect get_file_contents with an empty path and the selected ref. Prefer immutable commit addressing. For tagged resources use `repo://MindfulSkepticOrg/AgentOSGovernance/refs/tags/{tag}/contents/{path}` and require commit-bound directory metadata. Hash the exact bytes including the Git blob header with the repository's object algorithm. Reject incomplete listings, changed refs, errors and unverifiable responses.
3. Publish the prepared environment if applicable. In new and resumed chats check actual tool history against the expected release, current project instructions and safe failure behavior. Test without a checkout, with stale refs and with access unavailable in an isolated test. Never expose the PAT to untrusted code. Restore the approved settings or rotate a failed binding, then rerun the checks before resuming.
4. Record the tested release, environment, evidence and gaps here after material changes. For another platform document its independent startup and credential mechanism only after selecting it. Where no trusted startup or runtime access exists, mark the platform unsupported for governed work.

### IMP-3 Evidence

Direct PAT access from one Cloud environment retrieved and verified the three v1.2.0 documents without project scripts. This establishes connectivity in that environment only. The four-document release, instructions above, setting limits, secret propagation and automatic startup across contexts remain unverified. Instructions alone cannot guarantee a pre-read barrier or enforce unattended publication.
