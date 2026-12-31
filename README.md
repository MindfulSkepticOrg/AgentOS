# AgentOS

AgentOS is a personal framework for directing AI agents across conversations, software projects and providers. It describes who can authorize work, how agents verify results and where useful knowledge belongs.

The governance directory contains [Human Mandates](governance/HUMAN_MANDATES.md), the [Constitution](governance/CONSTITUTION.md), [project governance](governance/PROJECTS.md) and [software governance](governance/SOFTWARE.md). The [agent guide](AGENTS.md) helps maintainers navigate this repository.

## Using the framework

Each installation selects a full upstream commit with [zero or more Human Mandates](governance/CONSTITUTION.md#establish-governing-evidence). Create an independent private repository with **Use this template**. Personal configuration, memory and deployment records belong under [user/](user/) in that copy. [Optional update checks](docs/SYNC.md) detect new, changed and deleted framework files. When enabled, update proposals let you review those changes in a pull request. A working fork is for framework development. See [installation and adoption](docs/DEVELOPMENT.md#owner-controlled-rollout) and the [private instance model](docs/ARCHITECTURE.md#private-instance).

## Getting started

- [Project goals and acceptance criteria](docs/PRODUCT.md) explain what success looks like.
- [Architecture](docs/ARCHITECTURE.md) shows how the repositories and AI clients fit together.
- [Codex global instructions](clients/CODEX.md) provide the copyable startup block.
- [Private instance guide](docs/TEMPLATE.md) describes configuration, memory and deployment evidence.
- [Development and setup](docs/DEVELOPMENT.md) covers rollout and recovery.
- [Optional skills](docs/DEVELOPMENT.md#optional-skills) cover planning, reviews, project coordination and memory maintenance.
- [Recurring work](docs/DEVELOPMENT.md#recurring-work) explains standing delegation and pilot checks.
- The [changelog](CHANGELOG.md) summarizes changes by release.
- [Current state](docs/CURRENT_STATE.md) and [decisions](docs/DECISIONS.md) explain what remains open and why the design evolved.

This overview is informational. It grants no authority and defines no implementation requirements.
