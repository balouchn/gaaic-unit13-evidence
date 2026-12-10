# Five correlated audit events (simulated)

Rendered directly from `raw-evidence/audit-0300.jsonl`. This page is a local evidence view, not a cloud console or external scan result.

```jsonl
{"ts":"2026-11-24T03:00:12Z","corr_id":"8f2c1a","actor":"gateway","action":"checkout.accepted","src_ip":"10.2.7.9","target":"session/ab12","result":"allow","auth_kid":"kid-3"}
{"ts":"2026-11-24T03:00:12Z","corr_id":"8f2c1a","actor":"svc-auth","action":"auth.token_verified","src_ip":"10.2.7.10","target":"actor/svc-telemetry","result":"allow","auth_kid":"kid-3"}
{"ts":"2026-11-24T03:00:12Z","corr_id":"8f2c1a","actor":"svc-telemetry","action":"orders.delete","src_ip":"10.2.7.11","target":"order/5591","result":"allow","auth_kid":"kid-3"}
{"ts":"2026-11-24T03:00:12Z","corr_id":"8f2c1a","actor":"svc-payments","action":"payment.capture_checked","src_ip":"10.2.7.12","target":"order/5591","result":"allow","auth_kid":"kid-3"}
{"ts":"2026-11-24T03:00:12Z","corr_id":"8f2c1a","actor":"svc-database","action":"database.orders.delete","src_ip":"10.2.7.13","target":"order/5591","result":"allow","auth_kid":"kid-3"}
```
