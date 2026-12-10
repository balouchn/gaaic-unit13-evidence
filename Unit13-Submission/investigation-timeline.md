# Investigation Timeline

## Evidence scope

This is a reconstruction of the **simulated** request in `evidence-packet/raw-evidence/audit-0300.jsonl`,
not a live incident. The five sample records share correlation ID `8f2c1a` and carry the scenario
timestamp `2026-11-24T03:00:12Z`. That timestamp is part of the sample data; it is not an independently
verified wall clock. No immutable cloud log sink or original collector metadata is available.

| Time / sequence | Phase | Observation and evidence |
|---|---|---|
| `2026-11-24T03:00:12Z` (sample timestamp) | Detect | The simulated orders-service event records `orders.delete` for `order/5591`, result `allow`. It is one of five JSONL records with correlation ID `8f2c1a`. |
| Same sample timestamp; service order only | Scope | The shared ID links gateway, auth, orders, payments, and database sample events. The database record has no commit/rollback result, row count, or transaction ID. |
| Not recorded | Contain | No cloud policy, identity, or resource was changed. The `delete-denied.txt` item is a statement that cloud validation is required, not evidence that delete was denied. |
| Local verification, recorded in `evidence-packet/raw-evidence/detection-test.txt` | Verify | The labelled sample is replayed locally; one true positive matches and one benign look-alike does not. This verifies the local rule only, not a hosted GitHub Actions run until one is observed. |

## Investigation finding and gap

The sample supports a single correlated narrative, but not a claim that data was actually deleted:
there is no database commit/rollback result or affected-row count. It also cannot prove that the
logs were unaltered before collection because the sample is not sourced from an independently
controlled WORM sink. Containment and cloud detection remain unperformed.

## Next field

Add `rows_affected` (integer) and a transaction outcome (`committed`, `rolled_back`, `denied`, or
`error`) to the database audit event. This would distinguish an attempted operation from a
committed deletion.
