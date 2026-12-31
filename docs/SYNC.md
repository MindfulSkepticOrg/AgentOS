# Optional template updates

For a new private installation, follow the [sync quickstart](SYNC-QUICKSTART.md).

Private installations can track stable releases of the `MindfulSkepticOrg/AgentOS` template without a fork relationship. GitHub Actions runs on the private default branch on Tuesdays at 09:23 UTC or by manual dispatch. Both paths require explicit enablement. The updater only reads upstream.

For a private upstream, save a fine-grained personal access token as the **Actions repository secret** `AGENTOS_UPSTREAM_TOKEN` in the private installation. Grant **Contents: Read-only** on `MindfulSkepticOrg/AgentOS` alone and obtain any required organization approval. For a public upstream, omit the secret for anonymous reads. If GitHub denies access, the run stops. Check the token’s scope, approval and expiration before retrying.

## Upgrade an existing guide-only installation

Keep the existing private repository, history, secrets and variables. Disable scheduled updates and work on a review branch. The old guide baseline has no record of other files. Identify the exact template commit originally copied, including any later framework changes you already accepted. Compare it to a reviewed framework release. Apply that diff to the installation, excluding `user/**` and `.github/CODEOWNERS`. Resolve any local differences explicitly. Install the workflow files, updater, tests and full `manifest.json` together. The old updater cannot perform this migration.

Verify every managed file against the chosen release and inspect the complete staged diff. Confirm that personal files and reviewer controls are unchanged. Merge through review, then start with checks only. Later releases discover new files automatically.

## Start with checks only

1. Inspect the installed [workflow](../.github/workflows/template-sync.yml) and [reader](../.github/template-sync/sync.py). Restrict who can change these files and publish updates. Branch protection is optional. Use trusted GitHub-hosted runners. Ensure the upstream template has a published stable release.
2. Enable Actions and set the repository Actions variable `AGENTOS_TEMPLATE_SYNC_ENABLED` to `true`. Leave `AGENTOS_TEMPLATE_SYNC_SCOPE` unset. Run **Template updates** on the default branch. Review its private log for the version, commit and outcome. Check-only needs contents read access.
3. Review the reported additions, updates and deletions against the release. Pay particular attention to governance, skills, workflows, bootstrap and compatibility. Never import a release's personal defaults into an existing instance. A newer release does not change either installed URL.

## Permit private proposals

The updater can open review PRs before agent activation. It never approves or merges a PR, enables agent operations or changes the installed governance pin.

1. For an existing framework installation using the old pin check, clear `AGENTOS_TEMPLATE_SYNC_SCOPE` and cancel pending runs first. Review and install the new `.github/workflows/template-sync.yml`, `.github/template-sync/sync.py` and matching tests together on the private default branch. Keep the current baseline until the full release is applied. The old publisher cannot bootstrap this change while inactive.
2. For one PR covering all files, create a fine-grained token scoped to the private installation with **Contents**, **Pull requests** and **Workflows** set to **Read and write**. Save it once as the Actions repository secret `AGENTOS_WORKFLOW_WRITER`. Keep `AGENTOS_UPSTREAM_TOKEN` read-only. A token-created branch can trigger workflows before merge, so enable proposals only for a trusted release source.
3. Keep `AGENTOS_TEMPLATE_SYNC_ENABLED=true` and set the Actions repository variable `AGENTOS_TEMPLATE_SYNC_SCOPE` to `framework`. This enables proposals even if the legacy **Template proposals** row says disabled. The updater ignores the old pin and per-release workflow approval variables.
4. Run **Template updates**. Review the full diff and checks before merging. Branch rules and Code Owners can enforce review independently.

If the writer secret is absent, the publisher uses the built-in GitHub token. This fallback requires **Settings → Actions → General → Workflow permissions → Allow GitHub Actions to create and approve pull requests**. GitHub can block workflow file changes or suppress checks with this token.

Clear the scope to return to check-only mode. Set `AGENTOS_TEMPLATE_SYNC_ENABLED=false` to stop checks too. Cancel queued and running jobs when revoking access.

## What gets proposed

Both jobs resolve the latest stable `vMAJOR.MINOR.PATCH` release independently. The upstream token is read-only and redirects are rejected. The installation token stays local. Only the check and publish script steps receive the optional upstream secret.

Keep all personal files under `user/`. The updater excludes that entire directory, including future paths. It skips personal settings and memory blobs. GitHub requires the installation’s reviewer policy at a supported location, so `.github/CODEOWNERS` stays under local control. The updater regenerates `.github/template-sync/manifest.json` from release tree metadata.

Every other regular file is eligible by default, including new directories, dotfiles, governance, skills, tests, binary assets, executable files and the updater itself. Files retain their Git modes. Symlinks, submodules, unsafe paths, incomplete trees and changed files over 2 MiB stop the run. The installation and upstream must use the same Git object format.

The last accepted baseline records paths, modes and Git blob IDs. Newer releases can add files, update clean files and delete previously tracked files. Renames appear as deletions and additions. Local-only files and customizations survive when upstream leaves them alone. Conflicting changes stop the whole proposal. Reconcile them manually, then recheck. The PR can advance just the baseline if the release changes were already applied locally. Merging distributed files never changes the approved client pin. Review auto-discovered skills and instructions before checkout or merge.

### Review and recovery

The publisher builds a tree over the current private base, verifies every changed leaf and creates a new release branch without overwriting any ref. A pending proposal or previously proposed version suppresses duplicates. A failed run can leave unreachable Git objects or a branch. Inspect private remote state before retrying. If a branch exists without a PR, verify its exact parent, diff and tip before recovery. Never force-push. Review the actual release and PR contents as untrusted data. GitHub may require approving workflow runs separately. Reconfirm head, base, checks and human approval before **Rebase and merge**. To roll back, revert the guide and baseline together through review.

## Troubleshooting

Open **Actions → Template updates** and select the run. Expand **Check for framework updates** or **Create update pull request** in the relevant job.

| Symptom | What to check |
| --- | --- |
| Both jobs skipped | Run on the private repository’s default branch and confirm the Actions variable `AGENTOS_TEMPLATE_SYNC_ENABLED` is exactly `true`. |
| `No newer release` | Compare the logged version with the [local baseline](../.github/template-sync/manifest.json). A merge or tag alone does not publish a new stable release. |
| `Framework update available` but **propose** skipped | Set the Actions variable `AGENTOS_TEMPLATE_SYNC_SCOPE` to `framework` and start a new run. |
| Check stops before logging a release | Verify the upstream token’s access and expiration. Confirm GitHub marks a stable release with a tag such as `v3.0.4` as latest. |
| Proposal fails during publication | Check the writer token’s repository selection and permissions in the [quickstart](SYNC-QUICKSTART.md). Inspect existing branches and PRs before retrying. |
| Local customization or file and directory conflict | Compare the named path with the release, reconcile the conflict manually and rerun. |
| `Release already proposed.` | Look for a closed or merged PR for that version. Follow [review and recovery](#review-and-recovery) before making further changes. |

## Maintainers

Run `python3 -I -B -m unittest discover -s .github/template-sync -v`. From a clean revision containing all release changes, generate the starting baseline for new installations. Substitute the intended release tag, inspect the result and commit the manifest before tagging.

```sh
python3 -I -B .github/template-sync/sync.py baseline v3.0.3 > .github/template-sync/manifest.json
```

The generator reads the committed HEAD tree. The manifest excludes itself. Existing installations derive future baselines directly from release trees. Confirm inactive defaults, inspect history for private material and exercise a disposable installation before enabling production writes.
