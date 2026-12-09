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
- [ ] Screenshots of actual service reports, hosted Actions, and PR are pending. No screenshot is fabricated or included as proof of a result that was not observed.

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
- SHA-256 manifest: seven files verified.
- Analysis Memo PDF: exactly two pages.

Run `python tools/hash_manifest.py --root evidence-packet --verify` to revalidate the evidence
manifest.

## Hosted references

Repository: https://github.com/balouchn/gaaic-unit13-evidence (created; public).

Branch protection, Actions run, and pull-request URLs will be added only after the actual GitHub
configuration/run/PR has been verified. Do not merge the PR before instructor review.
