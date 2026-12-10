# CPS 5981 Unit 13 — Submission Instructions

This folder is the self-contained submission bundle. Read `UNIT13-COMPLETION-AUDIT.md` and
`FINAL-DELIVERABLES.md` first: they distinguish verified local simulations from account- or
cloud-dependent work still outstanding.

## Contents

- `Analysis-Memo-13.pdf` — two-page memo.
- `Analysis-Memo-13.tex` — Overleaf-ready LaTeX source.
- `logging-standard.md`, `detection/`, `investigation-timeline.md`, and
  `detection/two-cloud-compare.md` — the four main lab artifacts.
- `svc/`, `tests/`, and `tools/` — emitter, local validation, hash-chain demonstration, and
  manifest verification utilities.
- `evidence-packet/` — simulated raw events, local test outputs, custody note, and SHA-256
  manifest. Missing external reports are deliberately not represented as files. Its
  `screenshots/` subfolder contains labeled local evidence views, not provider-console screenshots.
- `UNIT13-COMPLETION-AUDIT.md` — all 40 checklist steps and their evidence/status.
- `FINAL-DELIVERABLES.md` — submission inventory, validation results, hosted links, and
  external account actions.

## Re-run local checks

From this directory, with Python 3.9 or later:

```powershell
python -m unittest discover -s tests -v
python detection\run_detection.py --rule detection\orders_delete_by_service.yml --events detection\events.labelled.jsonl --expect-fires 1
python tools\integrity_demo.py --events evidence-packet\raw-evidence\audit-0300.jsonl --output evidence-packet\raw-evidence\integrity-chain.jsonl
python tools\hash_manifest.py --root evidence-packet --verify
```

The evidence JSONL is simulated. A local hash chain does not enforce immutable storage, and
the completion audit identifies the actual ShipShield, CTOScore, AWS, and Google Cloud gaps.
Do not submit missing external results as if they were completed.
