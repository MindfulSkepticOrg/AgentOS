# Architecture

## Where information lives

| Location | Contents | Typical reader |
|---|---|---|
| Governance root | [Human Mandates](../HUMAN_MANDATES.md), [Constitution](../CONSTITUTION.md), [software governance](../SOFTWARE.md) | Agents performing governed work |
| Repository entry points and `docs/` | Orientation, design intent, decisions, setup, evidence and open questions | People and agents maintaining this project |
| [Optional skills](../.agents/skills/) | One self-contained Markdown procedure per task. Skills have no independent authority. | Clients that discover or explicitly retrieve a selected skill |
| Client settings | Installed discovery instructions and approved connections | One execution environment |
| Product repositories | Local instructions, intended behavior, implementation, tests, decisions and risks | Agents working on that product |
| Designated shared memory | Authorized reusable knowledge and preferences | Sessions with a relevant question and access |

## How a session finds context

The [Codex startup block](DEVELOPMENT.md#candidate-codex-global-instructions) identifies the remote source independently of a project checkout. The client resolves a revision and retrieves the applicable files. A software assignment also needs the target project’s verified instructions and relevant evidence. Its local documentation supports resumption without a coordinator.

For example, a device-specific test result stays with the product and its tested revision. A transferable lesson may be recorded separately if authorized and safe to share. A cross-project dependency can link to the owning interface without mirroring its specification.

## Portability

Git preserves committed records and history. Provider recall, search rankings and derived indexes are replaceable. They cannot reconstruct omissions from the original records. Credentials and access controls belong to the deployment environment. [Setup and recovery](DEVELOPMENT.md#cloud-access-and-recovery) describes the tested connection and its limits.
