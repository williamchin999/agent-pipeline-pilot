# Agent Pipeline Pilot

A free, GitHub native version of the @poteto agent loop.

Idea in one line: an agent may only merge what an independent agent has proved, on the exact commit SHA, with evidence attached to the pull request.

## The loop

1. Coordinator: reads the issue, restates the goal and the smallest change, picks a playbook, creates a branch. Never writes product code.
2. Builder: works alone on that branch in its own worktree. Reproduces first for bugs. Writes tests with the change.
3. Builder verification: runs `python -m tools.verify` and the test suite. Evidence lands in `evidence/verification.json`, tied to the git SHA.
4. Pull request: small, with the evidence and the finish condition in the description. Template: `.github/pull_request_template.md`.
5. Independent verifier: a different agent, ideally a different model. Checks out the exact PR head SHA, discards the builder claim, runs tests and verification again, confirms the change is really in the diff and really exercised.
6. Security reviewer: a third agent plus hard CI gates: CodeQL, secret scan, dependency audit.
7. Babysitter: owns the PR to merge ready. Conflicts first, then review threads, then CI. Every new push voids prior verification.
8. Merge and post merge check: merge only on green. Verification runs once more on `main`. A failure on main opens an issue automatically.
9. Gardener: every human correction becomes, in order, an architecture change, a lint rule or test, a skill update, and only last a note. That is how the loop gets trusted over time.

## Free stack

| Need in her stack | Free replacement used here |
|---|---|
| Cursor cloud agents | GitHub Actions runners (free tier) plus local git worktrees |
| Grok Bot coordinator | Agent role prompts in `agents/` run by any free tier model |
| Bugbot review | CodeQL, `scripts/security_scan.py`, pip audit, independent reviewer agent |
| pstack verification skill | `VERIFY.md`, `tools/verify.py`, `docs/FEATURE_MAP.md` |
| Paid model swarm | 2 to 3 free tier models in different roles: builder, verifier, security |

Free model options to plug into the roles: Gemini free tier, OpenRouter free models, or local Ollama models. The pipeline does not depend on any one model, because the roles and gates live in the repo, not in the chat.

## Run it

```bash
pip install -r requirements.txt
python -m pytest -q
python -m tools.verify
python -m app.cli add 2 3
```

## Trust ladder

Stage A: a human approves every merge.
Stage B: agents merge low risk PRs that carry full evidence and green CI.
Stage C: agents merge and a human reviews what landed on main after the fact.

Climb only when the evidence record earns it. Verification is approximation, so keep the ladder honest.

## Why an update cannot fake its way in here

The old failure mode: an agent verifies in its own workspace, says it works, and the change was never committed, never pushed, or your local app is still running an old build.

Five locks against it:
1. The verifier works in a fresh clone from the GitHub remote. Code that was never pushed is invisible there, so it fails.
2. Evidence is tied to a SHA. It must equal the PR head SHA exactly. In the pilot, the builder first produced evidence on the parent commit and that run counted as a fail until it was re run after the final commit.
3. Baseline check: new tests must fail on main and pass on the branch. A test that passes everywhere proves nothing.
4. Post merge, verification runs again on main itself, not on the branch.
5. Your manual check is `python scripts/check_landed.py`. It clones the remote fresh, runs everything, and prints the remote main SHA. If that passes and your app still looks old, the problem is your local copy: pull, restart, hard refresh, and compare the app's build stamp to that SHA.

## The intent gate (logic is what you wanted, not just present)
Presence checks prove code landed. Intent checks prove it does the thing you asked for. Before any builder runs, an intent agent restates your goal, turns your examples into locked acceptance tests it commits first, and records the spec hash. The builder cannot edit those tests. The verifier traces each acceptance criterion to a test and an evidence line, and runs the negative cases. See `agents/INTENT.md` and `playbooks/INTENT_GATE.md`.
