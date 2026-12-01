# Verification skill for this app

This is the most important file in the repo. Treat it like infrastructure.

## Launch
`pip install -r requirements.txt`

## Doctor
`python -m pytest -q` must pass before any drive step counts.

## Drive
Run the app like a real user through its CLI:
`python -m tools.verify`
That calls `python -m app.cli <op> <a> <b>` for every feature in `docs/FEATURE_MAP.md`, plus any extra checks a feature PR adds in `tools/verify_extra.json`.

## Evidence
`tools/verify.py` writes `evidence/verification.json` with the git SHA and a pass or fail per check. A PR description must paste that evidence and name its SHA. A claim of passing with no artifact is a fail.

## Cleanup
Evidence is regenerated per SHA. Never edit `evidence/verification.json` by hand.

## Maintain
When a feature lands, add its row to `docs/FEATURE_MAP.md` and its checks to `tools/verify_extra.json` in the same PR. If verification rots, every agent downstream is blind.
