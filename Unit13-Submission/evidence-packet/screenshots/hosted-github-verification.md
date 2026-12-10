# Hosted GitHub verification

Rendered directly from `raw-evidence/github-hosted-verification.txt`. This page is a local evidence view, not a cloud console or external scan result.

```text
Repository: https://github.com/balouchn/gaaic-unit13-evidence
Feature branch: feature/unit13
Commit: 597cc1cf8afc4045475d57c73509814c607069a4

Push-triggered GitHub Actions run:
https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48434542782
Event: push
Conclusion: success
Job: replay
Completed: 2026-12-09T23:52:33Z

Pull-request-triggered GitHub Actions run:
https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48434707535
Event: pull_request
Conclusion: success
Job: replay
Completed: 2026-12-09T23:53:37Z

Pull request:
https://github.com/balouchn/gaaic-unit13-evidence/pull/1
State: open; not merged
Base: main
Head: feature/unit13

Verified main protection:
- Required status check: replay; strict/up-to-date required
- Required approving reviews: 1; stale approvals dismissed
- Admin enforcement enabled
- Force pushes disabled
- Branch deletion disabled

Source: authenticated GitHub CLI API and workflow run views. This note records hosted status
at collection time; GitHub remains the authoritative source for current status.
```
