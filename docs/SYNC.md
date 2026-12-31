# Optional template updates

Private installations can track stable releases of the `MindfulSkepticOrg/AgentOS` template without a fork relationship. GitHub Actions runs on the private default branch on Tuesdays at 09:23 UTC or by manual dispatch. Both paths require explicit enablement. The updater only reads upstream.

For a private upstream, save a fine-grained personal access token as the **Actions repository secret** `AGENTOS_UPSTREAM_TOKEN` in the private installation. Grant **Contents: Read-only** on `MindfulSkepticOrg/AgentOS` alone and obtain any required organization approval. For a public upstream, omit the secret for anonymous reads. If GitHub denies access, the run stops. Check the token’s scope, approval and expiration before retrying.

## Upgrade an existing guide-only installation

Keep the existing private repository, history, secrets and variables. Disable scheduled updates and work on a review branch. The old guide baseline has no record of other files. Identify the exact template commit originally copied, including any later framework changes you already accepted. Compare it to a reviewed framework release. Apply that diff to the installation, excluding `user/**` and `.github/CODEOWNERS`. Resolve any local differences explicitly. Install the workflow files, updater, tests and full `manifest.json` together. The old updater cannot perform this migration.

Verify every managed file against the chosen release and inspect the complete staged diff. Confirm that personal files and reviewer controls are unchanged. Merge through review, then start with checks only. Later releases discover new files automatically.

## Start with checks only

1. Inspect the installed [workflow](../.github/workflows/template-sync.yml) and [reader](../.github/template-sync/sync.py). Protect them and the default branch from unauthorized changes. Use trusted GitHub-hosted runners. Ensure the upstream template has a published stable release.
2. Enable Actions and set the repository Actions variable `AGENTOS_TEMPLATE_SYNC_ENABLED` to `true`. Leave `AGENTOS_TEMPLATE_SYNC_PIN` unset. Run **Template updates** on the default branch. Review its private log for the version, commit and outcome. Check-only needs contents read access.
3. Review the reported additions, updates and deletions against the release. Pay particular attention to governance, skills, workflows, bootstrap and compatibility. Never import a release's personal defaults into an existing instance. A newer release does not change either installed URL.

## Permit private proposals

Keep check-only mode unless all conditions below are met. The following is a separate, narrow maintenance authorization. It does not enable agent publication.

- Have a human administrator confirm no bypass for writers, no bot use of the reviewer's identity and no other workflow that automatically approves or merges these proposals. Install a single catch-all line `* @your-human-login` in private `.github/CODEOWNERS` with an eligible human reviewer who has write access. If you need different ownership rules, keep checks only. Protect the default branch with an active GitHub **ruleset** requiring a PR, at least one approval, Code Owner review and dismissal on new pushes. Require the template review and test checks for these PRs. Enable automatic merged branch deletion. Test rejected self-approval, stale review and direct push on a disposable instance first.
- Verify GitHub permits the [workflow token](https://docs.github.com/en/actions/concepts/security/github_token) to create PRs in this repository. GitHub combines creation and approval in one setting. Evaluate all installed workflows before enabling it. Never grant agent access to the settings, variables, bypass rights or workflow edits.
- After normal activation, the Owner may change only **Template proposals** to `enabled` in [settings](../user/configuration/SETTINGS.md). Set the repository variable `AGENTOS_TEMPLATE_SYNC_SCOPE` to `framework` to explicitly authorize the broader proposal scope. Existing guide-only permissions alone cannot enable it. The updater requires schema 1 and both other publication flags disabled. Set `AGENTOS_TEMPLATE_SYNC_PIN` to the full human-approved upstream governance commit matching your installed URL. This is the scheduler's independent binding. It cannot read Codex personalization. Remove it before changing client pins. Re-enable only after verification.
- Disable the variable and cancel queued and running jobs to stop. Variables are snapshotted at queue time. Revoke access for an urgent stop. A settings change on the private default branch invalidates an in-flight base.

GitHub plan, organization rules, runner availability or API restrictions may prevent these controls. Never weaken them to publish. The workflow can check rule parameters and the ownership file, but cannot prove human identity, independent authorship or absence of bypass credentials. Verify these out of band. The write job's repository token has contents and PR write scopes. GitHub grants those permissions across the repository. The locally installed workflow, review code and its change controls are trusted components.

## What gets proposed

Both jobs resolve the latest stable `vMAJOR.MINOR.PATCH` release independently. The upstream token is read-only and redirects are rejected. The installation token stays local. Only the check and publish script steps receive the optional upstream secret.

Keep all personal files under `user/`. The updater excludes that entire directory, including future paths. It reads local settings for authorization and never downloads memory blobs. GitHub requires the installation’s reviewer policy at a supported location, so `.github/CODEOWNERS` stays under local control. The updater regenerates `.github/template-sync/manifest.json` from release tree metadata.

Every other regular file is eligible by default, including new directories, dotfiles, governance, skills, tests, binary assets, executable files and the updater itself. Files retain their Git modes. Symlinks, submodules, unsafe paths, incomplete trees and changed files over 2 MiB stop the run. The installation and upstream must use the same Git object format.

The last accepted baseline records paths, modes and Git blob IDs. Newer releases can add files, update clean files and delete previously tracked files. Renames appear as deletions and additions. Local-only files and customizations survive when upstream leaves them alone. Conflicting changes stop the whole proposal. Reconcile them manually, then recheck. The PR can advance just the baseline if the release changes were already applied locally. Merging distributed files never changes the approved client pin. Review auto-discovered skills and instructions before checkout or merge.

### Workflow changes

GitHub restricts writes under `.github/workflows/`. Check-only mode reports these changes with the rest. Before publishing a branch, review the exact release and all code its workflows could execute on push or pull request. Set `AGENTOS_APPROVED_WORKFLOW_SOURCE` to that full release commit ID and provide the installation-only Actions secret `AGENTOS_WORKFLOW_WRITER` for a dedicated automation identity with Contents, Pull requests and Workflows write permissions on the private installation alone. Keep it separate from the upstream reader and human reviewer. Remove temporary credentials and approval after use. Without both, the updater stops before writing any part of that proposal. You can also apply workflow changes through independent human review first and rerun the check.

### Review and recovery

The publisher builds a tree over the current private base, verifies every changed leaf and creates a new release branch without overwriting any ref. A pending proposal or previously proposed version suppresses duplicates. A failed run can leave unreachable Git objects or a branch. Inspect private remote state before retrying. If a branch exists without a PR, verify its exact parent, diff and tip before recovery. Never force-push. Review the actual release and PR contents as untrusted data. GitHub may require approving workflow runs separately. Reconfirm head, base, checks and human approval before **Rebase and merge**. To roll back, revert the guide and baseline together through review.

## Maintainers

Run `python3 -I -B -m unittest discover -s .github/template-sync -v`. From a clean revision containing all release changes, generate the starting baseline for new installations. Substitute the intended release tag, inspect the result and commit the manifest before tagging.

```sh
python3 -I -B .github/template-sync/sync.py baseline v3.0.1 > .github/template-sync/manifest.json
```

The generator reads the committed HEAD tree. The manifest excludes itself. Existing installations derive future baselines directly from release trees. Confirm inactive defaults, inspect history for private material and exercise a disposable installation before enabling production writes.
