# Bug fix playbook
1. Reproduce first. No repro, no fix.
2. Name the root cause with runtime evidence, not a guess.
3. Smallest fix that removes the cause. Belt and suspenders changes that might help do not ship.
4. Add a regression test that fails without the fix.
5. Then the standard loop: verify, PR, independent verifier, security, merge, verify on main.
