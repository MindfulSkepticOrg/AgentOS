# Current state

## Review baseline

The working fork integrated the unified template at `e3265bd` on 2026-12-28. Its [verification record](evidence/BASELINE.md) covers source, documentation and offline behavior. Verify the live branch again on resumption. A merged fork change establishes neither upstream release nor personal adoption.

**Next milestone — a verified read-only installation.** The v3.0.6 release supports zero mandates and optional branch protection. The proposed [data-only private layout](TEMPLATE.md#private-records) and [automatic shared memory](../governance/CONSTITUTION.md#automatic-shared-memory) need human review and [disposable verification](DEVELOPMENT.md#interactive-memory-checks) before release and adoption. Keep actual migration and client evidence [private](../user/DEPLOYMENT.md).

## Recommended order

This is a dependency order for planning. It grants no permission to change settings, publish or activate anything. Use the designated tracker for assignments. Replace resolved gaps here with links to their evidence.

1. **Establish the release candidate.** Verify live upstream access and compare its default and releases with the fork. Identify incompatible readers privately. Resolve [instruction integrity](#open-design-question) and exercise rejection of missing or invalid policy.
2. **Qualify a revision.** Independent human authorship of any mandates, full policy review and human upstream approval precede release. Follow the [acceptance sequence](DEVELOPMENT.md#acceptance-sequence).
3. **Prove read-only startup.** After explicit Owner selection, demonstrate the correct sources, schema, authority and effective skills in clean and resumed clients. Test stale checkouts, overrides and revoked access. Client discovery alone leaves behavior unverified.
4. **Test continuity in isolation.** With separately authorized synthetic data, verify correction, contention, lost acknowledgements, denied writes, backup and restore. Resume one software and one non-software assignment without relying on a previous conversation.
5. **Pilot recurring work.** After startup and continuity succeed, test one serialized read-only run, blocked-task switching, reply attribution and interruption using the [disposable checks](DEVELOPMENT.md#disposable-acceptance-checks). Keep questions as drafts.
6. **Evaluate writes per operation.** Require independent checks for current authority, revocation, exclusive writers, publication and any mandatory usage limits. Keep each unproven operation disabled.

**Optional parallel trial.** Once an accessible stable upstream release exists, test [template checks](SYNC.md) on a disposable private copy. Verify hosted permissions, human review, bypass restrictions and recovery before enabling proposals. This trial need not delay ordinary read-only use.

## Open design question

The Owner deferred whether edits to the root agent guide should require separate approval on the working fork. See the [instruction integrity decision](DECISIONS.md#instruction-integrity). No new editing restriction or permission has been adopted. Test effective instruction loading before relying on a writable checkout.
