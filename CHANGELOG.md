# AgentOS changelog

## v3.0.4

- Named the release check and PR creation steps in GitHub Actions so you can find their logs more easily.
- Added a [sync quickstart](docs/SYNC-QUICKSTART.md) and [troubleshooting guide](docs/SYNC.md#troubleshooting).

## v3.0.3

- [Framework update PRs](docs/SYNC.md#permit-private-proposals) can run before agent activation. The Actions variable `AGENTOS_TEMPLATE_SYNC_SCOPE=framework` authorizes proposals independently of personal settings and the governance pin. Clear it for check-only mode.
- Workflow files and other framework changes share one review PR. The installation can reuse one writer credential across releases.

## v3.0.2

- Added this changelog and linked it from the [README](README.md).
- Clarified which files framework updates cover. New installations also include guidance on keeping personal files under `user/`. Existing installations retain their own copy of `user/README.md`.

## v3.0.1

- Expanded [template updates](docs/SYNC.md) to discover new framework files and detect edits and deletions across releases. Conflicting local changes stop the proposal.
- Excluded the entire `user/` directory from updates and preserved local reviewer settings.
- Added support for reading private upstream releases with a read-only token.
