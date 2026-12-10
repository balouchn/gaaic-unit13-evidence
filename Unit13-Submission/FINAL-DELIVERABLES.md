# Final Deliverables and Verification

## Included

- [x] `Analysis-Memo-13.pdf` (two pages) and `Analysis-Memo-13.tex` (Overleaf-ready source).
- [x] Logging standard.
- [x] Detection rule, labelled events, runner, and GitHub Actions workflow.
- [x] Investigation timeline.
- [x] Two-cloud comparison with actual verification limits identified.
- [x] Complete detection, emitter, tests, and integrity/hash utilities.
- [x] Evidence packet with simulated raw events, test outputs, chain-of-custody note, and SHA-256 manifest.
- [x] Full 40-step completion audit.
- [x] Local evidence-view screenshots and final-deliverables screenshot are included under
  `evidence-packet/screenshots/`, including the five-event stream, local detection and
  integrity outputs, hosted GitHub CLI record, final deliverables, and generated folder
  inventory. They render the exact local source files and are identified as local views.
  They are not cloud-console or GitHub-UI screenshots.
- [ ] ShipShield, CTOScore, AWS/GCP, GitHub Actions UI, PR, and Explorer screenshots are
  unavailable; no screenshot is fabricated or represented as proof.

## External results that are not included

- ShipShield: no authenticated scan or exported verdict was obtained. No
  `evidence-packet/shipshield-verdict.pdf` is included.
- CTOScore: no before/after assessment or score was obtained. No
  `evidence-packet/ctoscore-before-after.pdf` is included.
- AWS: AWS CLI is unavailable in the workspace; no identity or permission check and no
  controlled event were performed. No AWS resources or paid services were provisioned.
- Google Cloud: no account is available; no live event was performed.
- LMS: the final upload remains a student action.

These are explicit evidence gaps, not passing results. The exact next manual actions are in
the completion audit and final handoff.

## Verification

Verified in `Unit13-Submission/`:

- 11 unit tests passed.
- Detection replay: one true positive detected, one benign look-alike ignored.
- Integrity demo: five chain entries verified against the event source; an altered copy was
  rejected. The output explicitly states that no append-only storage or access control is enforced.
- SHA-256 manifest: 20 files verified.
- Analysis Memo PDF: exactly two pages.

Run `python tools/hash_manifest.py --root evidence-packet --verify` to revalidate the evidence
manifest.

## Archive

The final ZIP is adjacent to this folder as `../Unit13-Final-Submission.zip`. It was verified
to open with 52 entries, all 20 evidence hashes valid, the memo at exactly two pages, and no
Git metadata, virtual environments, or Python cache files.

## Hosted references

Repository: https://github.com/balouchn/gaaic-unit13-evidence (created; public).

Branch: `feature/unit13`; latest verified commit: `8ddb90e14211bbd68b3312b9f18cb711ce1a179b`.

Branch protection on `main` is verified: strict required `replay` check, one approving review,
stale approvals dismissed, admins included, force-push and deletion disabled.

Push-triggered Actions run (success):
https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48434542782

PR-triggered Actions run (success):
https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48434707535

Latest push-triggered Actions run (success):
https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48436320570

Latest PR-triggered Actions run (success):
https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48436325951

Open, unmerged PR (`feature/unit13` -> `main`):
https://github.com/balouchn/gaaic-unit13-evidence/pull/1

The PR is blocked from merging until a required review is supplied. Do not merge before
instructor review.
