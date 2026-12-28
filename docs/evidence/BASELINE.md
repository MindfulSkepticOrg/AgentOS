# Framework verification baseline

## Unified template

Development PR #1 integrated the portable layout at `0146670`. PR #2 integrated the unified template at `e3265bd40f2f15415fee1341418eaf82ecf348080e88064c11b3ae62ad06838d`. Both merged on 2026-12-28 UTC. Use the development history for these references. Template copies have independent histories.

| Evidence | Result | Boundary |
|---|---|---|
| PR #2 head `22c401b` | Hosted test job passed. The template-branch review job was skipped for the development branch. | No observed hosted review of an updater PR. |
| Integrated tree `e3265bd` | Eight offline tests passed using Python, unrelated disposable Git histories and simulated API responses. The mandate blob matched the previous root file. | Covers proposal construction and selected rejection paths. Live permissions, private installation behavior and release eligibility remain unverified. |
| Owner-supplied independent session assessment of `e3265bd` | Recovered objectives, source boundaries, pinning, recurring work and major decisions. Historical rationale and the order of remaining checks required inference. | One reported walkthrough. It did not establish deployment state or enforcement. |

### Reproduce

In a disposable checkout of the named revision with Python 3 and Git, run:

```sh
python3 -I -B -m unittest discover -s .github/template-sync -v
git diff --check 0146670 e3265bd
test "$(git rev-parse 0146670:HUMAN_MANDATES.md)" = "$(git rev-parse e3265bd:governance/HUMAN_MANDATES.md)"
```

The last two checks need the original history. For a repeat continuity test give a fresh session only the repository and revision. Ask it to reconstruct a consequential change, its rejected alternative, observed verification, unresolved decision and next safe action. Require citations. Compare with the [decisions](../DECISIONS.md) and [open work](../CURRENT_STATE.md). Treat an unsupported claim of live adoption as a failure. A maintainer walkthrough cannot establish independent session behavior.

## Historical evidence

The following observations were recorded on 2026-12-27. To inspect their original scope use `git show 21ac379:docs/CURRENT_STATE.md` and `git show 21ac379:docs/DEVELOPMENT.md` in development history.

- Eight earlier Git exercises addressed stale reads, safe refresh, conflicting local files, interruptions, concurrent publication, rejected pushes, lost acknowledgements and narrow clones. These concerned Git behavior only.
- One read-only MCP check resolved upstream v2.0.0 and the then-default branch to `04e54c70` and verified five legacy files. The current pinned layout requires fresh verification.
- An isolated CLI listed the original twelve skills at repository and user scope. Repeat discovery and behavior checks for the current set in each intended client.

Keep actual consumer inventories, client pins and recovery evidence in the private installation. Preserve new evidence here only when it remains useful across installations.
