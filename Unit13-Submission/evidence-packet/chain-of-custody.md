# Chain of Custody

## Collection statement

The `raw-evidence/` files are lab artifacts in the current workspace. The five audit events are
**simulated JSONL** records with scenario timestamps; they are not exported from a production
system or an independently administered cloud sink. Existing files had no verifiable original
collector, collection time, or source-system signature. This note does not backdate or assert
those facts. The local SHA-256 manifest records the byte-for-byte state at the time this packet
was assembled; it does not prove the truth of the simulated events or protect the manifest from
replacement.

| Evidence item | Source and method | Provenance limitation | Digest |
|---|---|---|---|
| `raw-evidence/audit-0300.jsonl` | Existing workspace JSONL sample; copied into the packet | Simulated; original author/time not independently established | `SHA256SUMS` |
| `raw-evidence/detection-events.jsonl` | Labelled local true-positive and benign sample stream | Simulated test input | `SHA256SUMS` |
| `raw-evidence/detection-test.txt` | Output of local detection replay | Local test only; no Actions run implied | `SHA256SUMS` |
| `raw-evidence/integrity-chain.jsonl` | Hash chain generated locally from the simulated audit sample | Tamper-evident demo, not an access-controlled append-only sink | `SHA256SUMS` |
| `raw-evidence/integrity-test.txt` | Output of local chain/tamper test | Does not demonstrate cloud Object Lock or IAM controls | `SHA256SUMS` |
| `raw-evidence/delete-denied.txt` | Existing workspace note | Explicitly not an effective-policy validation | `SHA256SUMS` |

No ShipShield, CTOScore, AWS, or Google Cloud report was collected. Required report files are
intentionally absent rather than fabricated. For every listed file, the manifest contains the
SHA-256 digest calculated from the packet copy. Recalculate after any change.

Verify from the submission root:

```powershell
Get-FileHash -Algorithm SHA256 evidence-packet\raw-evidence\*
```

or, where `sha256sum` is available:

```sh
sha256sum -c evidence-packet/SHA256SUMS
```
