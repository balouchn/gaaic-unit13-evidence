# CPS 5981 Unit 13 — Operational Evidence and Investigation

This repository contains the lab implementation and a self-contained submission in
[`Unit13-Submission/`](Unit13-Submission/). The submission distinguishes local simulations from
external observations. No ShipShield, CTOScore, AWS, or Google Cloud report is represented as
collected unless the actual source export is present.

## Local verification

Requires Python 3.9 or later and the standard library:

```powershell
python -m unittest discover -s tests -v
python detection\run_detection.py --rule detection\orders_delete_by_service.yml --events detection\events.labelled.jsonl --expect-fires 1
python tools\integrity_demo.py --events evidence-packet\raw-evidence\audit-0300.jsonl --output evidence-packet\raw-evidence\integrity-chain.jsonl
python tools\hash_manifest.py --root evidence-packet --verify
```

The five-hop log and the two labelled detection records are simulated. The integrity script
demonstrates hash-chain tamper detection; it does not provision WORM storage or enforce IAM.

## Submission and status

- Four main lab artifacts: `logging-standard.md`, `detection/`, `investigation-timeline.md`,
  and `detection/two-cloud-compare.md`.
- The step-by-step rubric audit is `UNIT13-COMPLETION-AUDIT.md`.
- The hand-in folder and ZIP are `Unit13-Submission/` and `Unit13-Final-Submission.zip`.
- Outstanding external verification and account actions are listed in the audit and
  `Unit13-Submission/FINAL-DELIVERABLES.md`.
