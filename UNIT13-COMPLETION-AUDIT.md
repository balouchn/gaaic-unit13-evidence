# Unit 13 Completion Audit

This audit follows the instructor's 10 stations and 40 steps in `unit13/lab/stations.json`
from the supplied course bundle. “Complete” is used only for behavior actually run or a local
artifact whose relevant content was checked. A document describing an external action is not
proof that the action occurred. Local event streams are synthetic examples.

## Station 00 — Set up the three online labs

1. **Create GitHub account and `gaaic-unit13-evidence` repository.** Status: **COMPLETE**.
   `gh auth status` confirmed the signed-in GitHub CLI account (`balouchn`), and the requested
   public repository was created at https://github.com/balouchn/gaaic-unit13-evidence.
   Remaining repository changes are tracked under steps 16, 20, and 39.
2. **Sign in to ShipShield and connect the repository.** Status: **NOT VERIFIED**.
   The rubric's `app.shipshield.io/scan/gaaic-unit13-evidence` page failed to load. No connection
   or scan is evidenced. Remaining: authenticate/connect and scan actual committed samples.
3. **Sign in to CTOScore and create one client for this repo.** Status: **NOT VERIFIED**.
   The public site/help page loaded, but the application showed no authenticated workspace or
   assessment. Remaining: sign in, create/select the client, and run the two actual assessments.
4. **Open the Codespace.** Status: **NOT DONE**. No Codespace was opened. Remaining: start one
   from the hosted repository if the course requires it.

## Station 01 — Write the logging standard

5. **List who/what/when/from where/to what effect.** Status: **COMPLETE (local)**.
   Evidence: `logging-standard.md`, section 1.
6. **Define structured fields and ban free-text-only logs.** Status: **COMPLETE (local)**.
   Evidence: required field table in `logging-standard.md`; `svc/log.py` and tests use the fields.
7. **Define redaction for secrets, tokens, card data, and personal data.** Status:
   **COMPLETE (standard only)**. Evidence: source-side redaction section of `logging-standard.md`.
   Remaining: verify the actual committed samples with ShipShield; no scan claim is made.
8. **Define retention by log class and reason.** Status: **COMPLETE (local)**.
   Evidence: retention table and rationale in `logging-standard.md`.

## Station 02 — Thread a correlation ID through every hop

9. **Generate an edge ID if absent; accept an inbound ID if present.** Status:
   **COMPLETE (local test)**. Evidence: `svc/log.py`; `tests/test_logging.py`.
10. **Propagate ID on outbound calls and include it in every log.** Status:
    **COMPLETE (local simulation/test)**. Evidence: case-insensitive header propagation and
    five-hop required-field test in `tests/test_logging.py`. No real network call was made.
11. **Emit one structured JSON audit event per action.** Status: **COMPLETE (local)**.
    Evidence: `audit_event` in `svc/log.py`; five JSON objects in
    `evidence-packet/raw-evidence/audit-0300.jsonl`.
12. **Reproduce the five-service request and confirm one ID links all five logs.** Status:
    **COMPLETE (simulated local test)**. Evidence: five-hop test and five records with `8f2c1a`
    in `evidence-packet/raw-evidence/audit-0300.jsonl`.

## Station 03 — Make the logs evidence, not a story

13. **Ship events to an append-only/WORM sink outside app delete authority.** Status:
    **NOT DONE**. No cloud sink was provisioned or inspected. The local hash chain is not WORM.
14. **Remove delete/edit permissions from the application's log-store identity.** Status:
    **NOT DONE**. `evidence-packet/raw-evidence/delete-denied.txt` explicitly says no effective
    policy test was performed.
15. **Hash the evidence set and record it in chain of custody.** Status:
    **COMPLETE (local packet bytes only)** after the manifest verification below. Evidence:
    `evidence-packet/SHA256SUMS` and `evidence-packet/chain-of-custody.md`. Original sample
    provenance is not independently known; hashes do not validate event truth.
16. **Enable branch protection.** Status: **COMPLETE (verified remotely)**. Evidence:
    `evidence-packet/raw-evidence/github-hosted-verification.txt`; GitHub API confirms `main`
    requires the `replay` check and one review, dismisses stale approvals, enforces rules for
    admins, and disallows force-push and deletion.

## Station 04 — Detection as code and CI

17. **Add the service-account `orders.delete` detection rule.** Status: **COMPLETE (local)**.
    Evidence: `detection/orders_delete_by_service.yml`; ATT&CK references T1565.001 and T1070.
18. **Add labelled true-positive and benign look-alike samples.** Status:
    **COMPLETE (local)**. Evidence: `detection/events.labelled.jsonl` and
    `evidence-packet/raw-evidence/detection-events.jsonl`.
19. **Add CI replay asserting exactly one match.** Status: **COMPLETE (workflow/local tests)**.
    Evidence: `.github/workflows/detection-test.yml`; local replay output in
    `evidence-packet/raw-evidence/detection-test.txt`. Hosted workflow result is tracked in step 20.
20. **Push, inspect Actions, and confirm a green run.** Status: **COMPLETE (hosted)**.
    Latest push run for `8ddb90e`:
    https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48436320570 and latest
    PR run https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48436325951 both
    completed successfully; all test, replay, hash-chain, and manifest steps passed.

## Station 05 — Verify with ShipShield

21. **Scan the repository and committed log samples.** Status: **NOT DONE**.
    No authenticated ShipShield scan occurred.
22. **Read security/compliance scores and secret/PII findings.** Status: **NOT DONE**.
    No results exist.
23. **Fix findings and rescan.** Status: **NOT DONE**. Cannot assess without a real scan.
24. **Export and attach the ship verdict.** Status: **NOT DONE**.
    `evidence-packet/shipshield-verdict.pdf` is intentionally absent.

## Station 06 — Verify with CTOScore

25. **Run and save the BEFORE assessment with combined write/delete permissions.** Status:
    **NOT DONE**. No authenticated assessment exists.
26. **Apply the integrity change and run a second assessment.** Status: **NOT DONE**.
    No effective cloud permission change or second assessment was made.
27. **Read Security and Governance domains.** Status: **NOT DONE**. No actual scores exist.
28. **Export the before/after PDF.** Status: **NOT DONE**.
    `evidence-packet/ctoscore-before-after.pdf` is intentionally absent.

## Station 07 — Compare detection across two clouds

29. **AWS object deletion with a service role; verify CloudTrail and GuardDuty.** Status:
    **NOT DONE**. AWS CLI was unavailable; caller identity/permissions could not be queried.
    No resource was created and no paid service was enabled.
30. **Google Cloud deletion; verify Cloud Audit Logs and Security Command Center.** Status:
    **NOT DONE**. The user reports no Google Cloud account; no live test was invented.
31. **Record platform detection, latency, and prerequisites.** Status: **PARTIAL**.
    `detection/two-cloud-compare.md` documents equivalents and prerequisites, but actual findings
    and latency are explicitly unmeasured.
32. **Write the capability gap.** Status: **COMPLETE (limitations documented)**.
    Evidence: comparison conclusion states no cloud is observed and that unconfigured capability
    is not detection evidence.

## Station 08 — Reconstruct the investigation timeline

33. **Start from correlation ID and WORM evidence.** Status: **PARTIAL**.
    Timeline begins from the shared correlation ID; no WORM source exists, and the limitation is
    stated rather than implied away.
34. **Record real wall-clock times for detect/scope/contain/verify.** Status: **PARTIAL**.
    The simulated event timestamp is identified as sample data; containment did not occur and
    accurate timestamps for all phases were not retained.
35. **Note where reconstruction failed.** Status: **COMPLETE**.
    Evidence: missing database transaction result/row count and absence of independent WORM
    provenance are explicit findings in `investigation-timeline.md`.
36. **State the next logging field to add.** Status: **COMPLETE**.
    Evidence: add `rows_affected` and transaction outcome in `logging-standard.md` /
    `investigation-timeline.md`.

## Station 09 — Assemble and submit

37. **Assemble custody note, hashes, external verdicts, and raw evidence.** Status:
    **PARTIAL**. Local custody note, manifest, and raw samples are included; actual ShipShield,
    CTOScore, and cloud exports do not exist and are not fabricated.
38. **Confirm `SHA256SUMS` verifies.** Status: **COMPLETE (local final folder)**.
    `python tools/hash_manifest.py --root evidence-packet --verify` passed with 20 listed
    files in the assembled `Unit13-Submission/` folder.
39. **Open a PR from `feature/unit13` with four artifacts.** Status: **COMPLETE (open)**.
    https://github.com/balouchn/gaaic-unit13-evidence/pull/1 targets `main`; state is OPEN,
    not merged. It contains the four main artifacts and evidence packet.
40. **Submit PR link and two-page Analysis Memo 13 to the LMS.** Status: **NOT DONE**.
    LMS access and final upload are student actions; the local memo is included in the packet.

## Verification snapshot

Local test results, hosted URLs, final hash-manifest verification, account-specific reports,
and remaining manual actions are recorded in `Unit13-Submission/FINAL-DELIVERABLES.md`.
No missing external result is replaced with a placeholder report or screenshot.
