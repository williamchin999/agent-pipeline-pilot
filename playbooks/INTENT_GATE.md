# Intent gate playbook
1. Intent agent restates the goal; the user corrects the restatement. This is the one human approval that happens before code.
2. Intent agent writes the acceptance file and locked tests from the user's own examples, and commits them first.
3. Builder implements against the locked tests. Builder cannot edit them.
4. Verifier checks traceability: each acceptance criterion to its test to its evidence line, plus the negative cases.
5. Verifier also attacks the premise: try inputs the spec did not list and report what the code does. Surprises go back to the user as spec questions, not silent builder choices.
6. For UI work, add a golden screenshot baseline; the check diffs against the frozen baseline instead of judging by eye.
7. For state machines or money or auth, add property tests, and model the states on paper or in TLA+ when the cost of a wrong state is high.
