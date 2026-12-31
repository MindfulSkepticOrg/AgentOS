# Architecture

## Where information lives

| Location | Contents | Typical reader |
|---|---|---|
| Pinned governance | [Human Mandates](../governance/HUMAN_MANDATES.md), [Constitution](../governance/CONSTITUTION.md), [project governance](../governance/PROJECTS.md), [software governance](../governance/SOFTWARE.md) | Agents performing governed work |
| Repository entry points and `docs/` | Orientation, design intent, decisions, setup, evidence and open questions | People and agents maintaining this project |
| [Optional skills](../.agents/skills/) | One self-contained Markdown procedure per task. Skills have no independent authority. | Clients that discover or explicitly retrieve a selected skill |
| Client settings | Installed discovery instructions and approved connections | One execution environment |
| Project records | Objectives, constraints, evidence, decisions and risks, plus implementation and tests where applicable | Agents working on that product |
| Designated shared memory | Authorized reusable knowledge and preferences | Sessions with a relevant question and access |

## How a session finds context

The [Codex startup block](../clients/CODEX.md) identifies the remote source independently of a project checkout. The client verifies the approved upstream commit and retrieves the applicable files. Updates wait for explicit adoption. Human Mandates exist only at that revision. A software assignment also needs the target project’s verified instructions and relevant evidence. Its local documentation supports resumption without a coordinator.

For example, a device-specific test result stays with the product and its tested revision. A transferable lesson may be recorded separately if authorized and safe to share. A cross-project dependency can link to the owning interface without mirroring its specification.

## Private instance

The same distribution creates independent private installations. Only [user/](../user/) holds live personal records. The [instance guide](TEMPLATE.md) describes their layout. The pinned Constitution defines the meaning of configuration values. Read governance, compatibility and skills from the installed upstream commit. [Template updates](SYNC.md) cannot adopt that commit. Trusted client settings bind its identity and configuration source. The Owner controls the governance pin, delegation and resource limits. Agents may maintain authorized factual notes under a separate memory path. The Owner can enable [automatic shared memory](../governance/CONSTITUTION.md#automatic-shared-memory) even when credentials can write beyond the memory folder. The folder defines permitted changes but cannot prevent other writes.

Keep personal setup, tool verification, migration inventory and recovery evidence in the [private deployment record](../user/DEPLOYMENT.md). Keep reusable [framework evidence](evidence/BASELINE.md) independent of any installation. Neither upstream nor a working fork needs a list of users, installations or monitored repositories. A project remains usable without unrelated shared memory. Missing mandatory configuration stops dependent work.

## Recurring project work

A project can be a software product, career investigation, trip or household responsibility. Keep enough context to identify the goal, constraints, decisions, evidence and next action. A small project can use one private record and a tracker. Software work adds [software safeguards](../governance/SOFTWARE.md). Use a calendar for time-critical reminders.

The Owner can designate a private, versioned [standing delegation](DEVELOPMENT.md#recurring-work) outside governance. A replaceable scheduler starts a fresh session. The [recurring-work skill](../.agents/skills/recurring-work/SKILL.md) selects a bounded increment and returns progress to the owning records. No persistent coordinator or complete portfolio registry is required.

Keep tasks and questions in the designated project tracker. One private GitHub Project can aggregate repository issues for filtering and ranking. Give each field one source. For example, use issue labels for eligibility, pause and pending decisions, issue closure for completion and a board field for portfolio rank. Avoid duplicating status. Keep sensitive details out of shared views and notifications.

## Portability

Git preserves committed records and history. Provider recall, search rankings and derived indexes are replaceable. They cannot reconstruct omissions from the original records. Credentials and access controls belong to the deployment environment. [Setup and recovery](DEVELOPMENT.md#cloud-access-and-recovery) describes verification and recovery.
