# Feature playbook
1. Coordinator states goal, smallest change, and finish condition.
2. Builder sketches the data shape and the CLI surface before coding.
3. Builder implements, adds tests, adds a feature map row and verify checks.
4. Builder runs tests and verification, opens PR with evidence.
5. Verifier re runs everything on the exact SHA.
6. Security reviews and CI gates run.
7. Babysitter takes it to merge ready. Merge, then verify on main.
