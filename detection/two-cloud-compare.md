# Two-cloud detection comparison

## Scope and observation status

The lab's controlled event is deletion of one disposable object by a dedicated service identity.
No live cloud event was generated for this submission. AWS CLI is not installed in the inspected
workspace, no AWS caller identity or permissions could be queried, and the operator reports no
Google Cloud account. No resource was created, no paid service was enabled, and no account-level
configuration was changed. Thus, the table below records service equivalents and prerequisites,
not observed results.

| Capability | AWS equivalent | Google Cloud equivalent | Actual observation | Latency |
|---|---|---|---|---|
| Audit event | CloudTrail management events; S3 object-level data events for object deletion | Cloud Audit Logs Admin Activity; Data Access logs for object deletion | Not tested in either cloud | Not measured |
| Managed detection | GuardDuty (where the activity matches a supported finding type) | Security Command Center / Event Threat Detection (edition and detector dependent) | No finding queried | Not measured |
| Immutable evidence | S3 Object Lock with a separately controlled bucket and retention policy | Cloud Storage retention policy / bucket lock, with separate administrative authority | No storage policy tested | Not measured |
| Log collection and alerting | CloudWatch Logs / EventBridge routing, subject to configuration and cost | Cloud Logging sinks, log-based metrics and alerting | No pipeline configured | Not measured |

## Evidence needed for a real comparison

On AWS, an authorized disposable account would need a dedicated test identity, an isolated
test bucket/object, a trail configured for the bucket's S3 data events, and access to query
CloudTrail. GuardDuty status and findings can be read only if the detector is enabled in the
region. S3 Object Lock requires bucket-level setup and a retention mode; CloudWatch Logs and
data-event delivery may incur charges. These controls must not be enabled without explicit
approval and a cost review. The event should be generated only after verifying the target is
disposable and the identity is limited to that target.

For Google Cloud, equivalent access requires a project and disposable bucket, a dedicated
service account, appropriate Cloud Audit Logs Data Access configuration, permission to query
logs, and an enabled Security Command Center edition/detector. Bucket retention/lock settings
also require project permissions and can restrict deletion. No live Google Cloud validation is
possible until an account/project and the necessary authorization exist.

## Gap and conclusion

The only event in this repository is a **simulated application JSONL sample**, not a CloudTrail
or Cloud Audit Logs record. The local integrity-chain demonstration is also not a cloud WORM
configuration. With neither cloud actually exercised, this submission cannot say which platform
surfaced the deletion, whether a managed finding was produced, or how quickly. Capability not
configured and tested is not evidence of detection.
