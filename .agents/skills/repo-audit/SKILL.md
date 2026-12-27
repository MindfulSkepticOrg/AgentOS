---
name: repo-audit
description: Check repository or environment health, instruction discovery, documentation structure, permissions and automation. Use for operational audits.
---

Read only. Work from authorized repository views, file contents and existing results. Do not change files or refs, execute project code, trigger jobs, probe writes or save notes. Redact credentials and private evidence.

## Health check

- Identify the environment, authorized scope, applicable governance and target revision. If mandatory governance cannot be established, report the failure and mark dependent checks unverified.
- Compare the live remote revision with the available checkout, task branch and pending work. Distinguish an intended branch difference from stale evidence. If no checkout is available, limit claims to remote evidence.
- Compare configured capabilities with what the current session can actually see. Check instructions, overrides, skill discovery, repository access and Cloud diff visibility. For an authorized portfolio check, report each target separately.
- Inspect existing settings and recent run results where accessible. Separate configured, enabled, skipped, successful and untested behavior. A hosted run cannot establish a particular client’s health.

Return a compact table of check, result, evidence and next action. Use PASS, FAIL, WARNING or UNVERIFIED. For a quick health request stop here.

## Full audit

Inspect the file inventory, project entry points, local links and referenced headings. Follow links through the repository view. Check whether the human overview matches current behavior and whether each relevant responsibility has a discoverable owner. Allow justified consolidation. Describe omissions if only a sample was checked.

Trace one task from instruction discovery through evidence selection, access, review, publication and recovery. Examine applicable roles, memory, skills and automation for contradictions, duplicate writers, stale assumptions and missing safeguards.

Report supported findings with file locations or check results. Rank up to five by impact, change risk and ongoing cost. Give a minimal correction and verification step for each. If ratings are useful, score value and change risk separately from 1 to 5 and explain the scores. Distinguish observed failures from untested concerns.
