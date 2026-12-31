# Set up framework updates

In your private installation, open **Settings → Secrets and variables → Actions**. Use the **Secrets** tab for tokens and **Variables** for the two switches.

| Repository secret | Fine-grained token access |
| --- | --- |
| `AGENTOS_UPSTREAM_TOKEN` | Only the private upstream repository, with **Contents** set to **Read-only** |
| `AGENTOS_WORKFLOW_WRITER` | Only your private installation, with **Contents**, **Pull requests** and **Workflows** set to **Read and write** |

1. For a public upstream omit the upstream token. For a private upstream save it first. Set the repository variable `AGENTOS_TEMPLATE_SYNC_ENABLED` to `true`. Leave `AGENTOS_TEMPLATE_SYNC_SCOPE` unset for check-only mode.
2. Open **Actions → Template updates → Run workflow**. Select the default branch. In the **check** job, expand **Check for framework updates** to see the latest release and any proposed changes.
3. To receive review PRs, save the writer token and set `AGENTOS_TEMPLATE_SYNC_SCOPE` to `framework`. Only enable this for a trusted upstream because a proposed workflow can run before merge.
4. Run the workflow again or wait for Tuesday at 09:23 UTC. When an eligible update is available, review the PR and its checks before merging. The updater skips `user/`.

Clear the scope to return to check-only mode. See [troubleshooting](SYNC.md#troubleshooting) for skipped jobs and failed runs.
