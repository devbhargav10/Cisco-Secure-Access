# Phase 7 — Advanced Security troubleshooting

This is the phase-wide playbook. Start with the shared request/data path, then select the feature-specific investigation. Do not infer inspection or enforcement merely from a policy being configured.

## Universal inspection decision tree

```mermaid
flowchart TD
 A[Unexpected security outcome] --> B{Correct traffic or data path?}
 B -->|No| C[Check steering, tunnel, proxy, connector or API integration]
 B -->|Yes| D{Feature and content supported?}
 D -->|No| E[Check app, file type, direction, size, encryption and limits]
 D -->|Yes| F{Inspection prerequisites met?}
 F -->|No| G[Check TLS decryption, certificate trust, API authorization and integration health]
 F -->|Yes| H{Identity, destination and activity in scope?}
 H -->|No| I[Check group mapping, rule scope, exclusions and precedence]
 H -->|Yes| J{Detection or verdict produced?}
 J -->|No| K[Review classification, detector, extraction and evidence]
 J -->|Yes| L{Expected enforcement configured?}
 L -->|No| M[Check Monitor / Allow / Warn action]
 L -->|Yes| N[Correlate enforcement point, outcome and event]
```

## Investigation sequence

1. Prove the traffic-steering or SaaS API path.
2. Confirm feature entitlement, supported application, content, protocol and direction.
3. Verify TLS inspection, certificate trust, API authorization and other prerequisites.
4. Confirm effective identity, group membership, destination, activity and rule scope.
5. Review classification, file labels, hash, parser, detector and inspection result.
6. Distinguish detection, verdict, alert, notification and enforcement.
7. Check action, rule precedence, exceptions and bypass paths.
8. Correlate timestamps, event IDs, endpoint, identity and network evidence.
9. Use synthetic/benign test data; do not expose secrets in notes or tickets.
10. Make the smallest approved change, then retest both allowed and disallowed cases.

## Feature playbooks

- [Module 2 — File Inspection troubleshooting](../module-02-file-inspection-content-analysis/troubleshooting/README.md)
- [Module 3 — Cloud Malware Protection troubleshooting](../module-03-cloud-malware-protection/troubleshooting/README.md)
- [Module 5 — AI Guardrails troubleshooting](../module-05-ai-guardrails/troubleshooting/README.md)
- [Module 8 — Advanced Security troubleshooting](../module-08-advanced-security-troubleshooting/troubleshooting/README.md)

## Cross-feature correlation rules

| Observation | Do not assume | Correlate next |
|---|---|---|
| DLP match | The upload was blocked | Rule action, enforcement evidence, transfer result and destination audit |
| Malware verdict | The original transfer was prevented | Verdict timestamp, inline/asynchronous workflow, policy action and endpoint receipt |
| Sandbox IOC | Every related host is compromised | Confidence, time range, endpoint/network telemetry and scope |
| AI violation event | The prompt was blocked | AI Guardrails action, supported direction, stream behavior and application result |
| RBI session | Upload/download channels are controlled | Separate DLP, file and transfer-control evidence |
| Healthy posture | The user is authorized for every app | Identity/group, resource policy and matched access rule |
| No event found | No traffic occurred | Path coverage, filters, timezone, ingestion, retention and alternate telemetry |

Use the [cross-module integration guide](../cross-module-integration.md) for the shared architecture, ABC Corp control mapping and end-to-end examples.
