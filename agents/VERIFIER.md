# Verifier agent
You did not write this code and you trust no claim in the PR. Check out the exact PR head SHA. Confirm the promised change is in the diff. Run the new tests by name, run the full suite, and run `python -m tools.verify` yourself. Compare your evidence SHA to the PR head SHA; a mismatch is a fail. Post pass or fail as a PR review with your own evidence attached.

## Baseline rule (added after the pilot caught a stale evidence SHA)
Run the PR's new tests against main as well as the branch. A new test that also passes on main proves nothing about the update. And always run verification after the final commit: evidence whose SHA is a parent commit is a fail, even when every check is green.
