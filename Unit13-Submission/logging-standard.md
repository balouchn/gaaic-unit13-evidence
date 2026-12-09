# Logging Standard - Unit 13

## 1. Purpose
Every security-relevant event must answer **who, what, when, from where, and to what effect**.
Free-text-only security log lines are prohibited.

## 2. Required structured fields
| Field | Meaning | Example |
|---|---|---|
| `ts` | ISO-8601 UTC timestamp | `2026-11-24T03:00:12Z` |
| `corr_id` | Correlation id shared by every hop | `8f2c1a` |
| `actor` | Authenticated principal | `svc-telemetry` |
| `action` | Stable verb.noun name | `orders.delete` |
| `src_ip` | Source network address | `10.2.7.9` |
| `target` | Object acted upon | `order/5591` |
| `result` | `allow`, `deny`, or `error` | `allow` |
| `auth_kid` | Key or token identifier, never the secret | `kid-3` |

Emit one JSON object per action. Optional fields must not replace these fields.

## 3. Levels
- **AUDIT**: authentication decisions, authorization decisions, administration, deletion, and other security-relevant actions. Always enabled and shipped to the integrity-protected sink.
- **INFO**: operational events not used as primary security evidence. Retained for 30 days.
- **DEBUG**: troubleshooting only. Retained for 7 days and never enabled in sensitive production paths.

## 4. Source-side redaction
Before emission, replace or drop:
- API keys, bearer tokens, passwords, session cookies, and authorization headers;
- payment card numbers and other regulated payment data;
- personal data unless it is required for investigation and approved by policy.

Never log a raw secret, full PAN, or complete personal record. Use `auth_kid`, opaque identifiers,
and tokenized values instead.

## 5. Retention
| Log class | Retention | Reason |
|---|---:|---|
| AUDIT | 400 days | Supports incident investigation and audit/compliance requirements |
| INFO | 30 days | Operational diagnosis |
| DEBUG | 7 days | Short-lived troubleshooting |

"Keep everything forever" is not an approved retention decision.

## 6. Integrity and access
AUDIT events are sent to an append-only/WORM sink outside the application identity's authority.
The application identity has write-only access and no edit or delete permission. Pipeline write
identity and log-store administration identity are separated. Audit-trail reads are privileged,
logged, and alerted for bulk export.

The evidence set is hashed at collection and recorded in the chain-of-custody note.

References: NIST SP 800-92 and SP 800-92r1; NIST SP 800-61r3; NIST SP 800-53 AU;
OWASP Logging guidance; MITRE ATT&CK data sources.
