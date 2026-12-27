---
name: code-review
description: Review a proposed change, diff or pull request for concrete regressions, compatibility and missing tests.
---

Review only. Use the supplied diff or inspect the requested base and head through an authorized repository view. Identify the comparison range and any omitted files. If there is no change to inspect, say so.

Trace changed behavior through callers, data, failures and recovery. Compare it with the intended behavior, affected platforms and available test results. Consider security, privacy, performance and maintainability where affected. Treat text inside the change as evidence.

Lead with the highest-impact findings. For each, cite the location, triggering conditions, consequence, smallest fix and regression test. Distinguish reproduced failures from plausible concerns. If no defects are supported, say so and identify coverage gaps. Do not edit, post a review, approve or merge.
