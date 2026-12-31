# Optional template updates

Private installations can track stable releases of the `MindfulSkepticOrg/AgentOS` template without a fork relationship. GitHub Actions runs on the private default branch on Tuesdays at 09:23 UTC or by manual dispatch. Both paths require explicit enablement. The updater only reads upstream.

For a private upstream, save a fine-grained personal access token as the **Actions repository secret** `AGENTOS_UPSTREAM_TOKEN` in the private installation. Grant **Contents: Read-only** on `MindfulSkepticOrg/AgentOS` alone and obtain any required organization approval. For a public upstream, omit the secret for anonymous reads. If GitHub denies access, the run stops. Check the token’s scope, approval and expiration before retrying.

Existing installations need a one-time manual update of both the workflow and reader from the same reviewed revision. The guide updater cannot install these files.

## Start with checks only

1. Inspect the installed [workflow](../.github/workflows/template-sync.yml) and [reader](../.github/template-sync/sync.py). Protect them and the default branch from unauthorized changes. Use trusted GitHub-hosted runners. Ensure the upstream template has a published stable release.
2. Enable Actions and set the repository Actions variable `AGENTOS_TEMPLATE_SYNC_ENABLED` to `true`. Leave `AGENTOS_TEMPLATE_SYNC_PIN` unset. Run **Template updates** on the default branch. Review its private log for the version, commit and outcome. Check-only needs contents read access.
3. Compare release changes to governance, skills, workflow code, bootstrap and compatibility separately. These always require manual review. Never import a release's personal defaults into an existing instance. A newer release does not change either installed URL.

## Permit private proposals

Keep check-only mode unless all conditions below are met. The following is a separate, narrow maintenance authorization. It does not enable agent publication.

- Have a human administrator confirm no bypass for writers, no bot use of the reviewer's identity and no other workflow that automatically approves or merges these proposals. Install a single catch-all line `* @your-human-login` in private `.github/CODEOWNERS` with an eligible human reviewer who has write access. If you need different ownership rules, keep checks only. Protect the default branch with an active GitHub **ruleset** requiring a PR, at least one approval, Code Owner review and dismissal on new pushes. Require the template review and test checks for these PRs. Enable automatic merged branch deletion. Test rejected self-approval, stale review and direct push on a disposable instance first.
- Verify GitHub permits the [workflow token](https://docs.github.com/en/actions/concepts/security/github_token) to create PRs in this repository. GitHub combines creation and approval in one setting. Evaluate all installed workflows before enabling it. Never grant agent access to the settings, variables, bypass rights or workflow edits.
- After normal activation, the Owner may change only **Template proposals** to `enabled` in [settings](../user/configuration/SETTINGS.md). The first version requires schema 1 and both other publication flags disabled. Set `AGENTOS_TEMPLATE_SYNC_PIN` to the full human-approved upstream governance commit matching your installed URL. This is the scheduler's independent binding. It cannot read Codex personalization. Remove it before changing client pins. Re-enable only after verification.
- Disable the variable and cancel queued and running jobs to stop. Variables are snapshotted at queue time. Revoke access for an urgent stop. A settings change on the private default branch invalidates an in-flight base.

GitHub plan, organization rules, runner availability or API restrictions may prevent these controls. Never weaken them to publish. The workflow can check rule parameters and the ownership file, but cannot prove human identity, independent authorship or absence of bypass credentials. Verify these out of band. The write job's repository token has contents and PR write scopes. GitHub does not limit that token to two paths. The locally installed workflow, review code and its change controls are trusted components.

## What gets proposed

Only the check and publish script steps receive the optional upstream secret. They use the installation’s built-in `GITHUB_TOKEN` only for the installation repository. Upstream requests reject redirects and never retry with the installation token. Only stable `vMAJOR.MINOR.PATCH` releases marked latest are considered. Both jobs independently read fixed paths from immutable trees. The private tree lookup sees path metadata. No memory blob is requested. No downloaded code runs. The publisher rechecks pinned governance, the schema, private settings and review requirements. It only proposes [the portable guide](TEMPLATE.md) and its locally regenerated [baseline](../.github/template-sync/manifest.json). Unrecognized paths, `user/**`, governance, credentials, executable content and the updater cannot be selected by an incoming manifest.

A clean local hash matching the previous baseline permits a proposal. Equal content, older versions and unchanged upstream content do nothing. Local changes or deletions need manual reconciliation. Never edit the baseline simply to suppress a conflict. Keep a customized guide to opt out of guide updates. When explicitly accepting the upstream guide, update its baseline in the same review.

The publisher builds a tree over the current private base, verifies every changed leaf and creates a new release branch without overwriting any ref. A pending proposal or previously proposed version suppresses duplicates. A failed run can leave unreachable Git objects or a branch. Inspect private remote state before retrying. If a branch exists without a PR, verify its exact parent, diff and tip before recovery. Never force-push. Review the actual release and PR contents as untrusted data. GitHub may require approving workflow runs separately. Reconfirm head, base, checks and human approval before **Rebase and merge**. To roll back, revert the guide and baseline together through review.

## Maintainers

Run `python3 -I -B -m unittest discover -s .github/template-sync -v`. Before tagging a release, update the distributed baseline from the repository root, substituting the intended stable version:

```sh
(cd .github/template-sync && python3 -B -c 'from pathlib import Path; import sync; Path("manifest.json").write_bytes(sync.manifest("v1.0.0", Path("../../docs/TEMPLATE.md").read_bytes()))')
```

The initial baseline uses v0.0.0 before the first release. Review the generated change. Publish only clean inactive defaults, inspect repository history before public distribution and never publish a private installation. Test against an unrelated disposable private template copy before enabling production writes.
