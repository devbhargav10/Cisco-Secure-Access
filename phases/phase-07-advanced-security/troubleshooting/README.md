# Phase 7 — Advanced Security Troubleshooting

This is the cross-module triage guide. Feature-specific steps belong in the corresponding module's troubleshooting folder so that the same playbook is not copied into multiple places.

## Universal inspection decision tree

```mermaid
flowchart TD
 A[Unexpected security outcome] --> B{Correct traffic or data path?}
 B -->|No| C[Check steering, tunnel, proxy, connector or API integration]
 B -->|Yes| D{Feature and content supported?}
 D -->|No| E[Check app, file type, direction, size, encryption and limits]
 D -->|Yes| F{Inspection prerequisites met?}
 F -->|No| G[Check TLS decryption, API authorisation and certificates]
 F -->|Yes| H{Identity, destination and activity in scope?}
 H -->|No| I[Check group mapping, rule scope, exclusions and precedence]
 H -->|Yes| J{Detection or verdict produced?}
 J -->|No| K[Review classification, detector, extraction and evidence]
 J -->|Yes| L{Expected enforcement configured?}
 L -->|No| M[Check Monitor / Allow / Warn action]
 L -->|Yes| N[Correlate enforcement point and event]
```

## Cross-module investigation checklist

1. Establish the exact user, device, timestamp, destination, direction and activity.
2. Prove traffic steering or SaaS API coverage before evaluating a detector.
3. Confirm entitlement, supported application/protocol/content and inspection direction.
4. Verify TLS inspection, certificate trust, API authorisation or other prerequisites.
5. Confirm effective identity, group membership, destination, activity and policy scope.
6. Review classification, file labels, hash, parser result, scan status and inspection evidence.
7. Distinguish detection, verdict, alert, notification and enforcement.
8. Review Monitor/Allow/Warn/Block action, policy precedence, exceptions and bypasses.
9. Correlate timestamps and event IDs with endpoint, identity, DNS, proxy and network evidence.
10. Use synthetic/benign test data. Never expose credentials, customer records or confidential payloads in notes or tickets.

## Module-specific playbooks

- [Module 5 — AI Guardrails troubleshooting](../module-05-ai-guardrails/troubleshooting/README.md)
- Module 2 troubleshooting guidance is included in the [Module 2 lesson](../module-02-file-inspection-content-analysis/README.md).
- Module 8 will become the dedicated advanced troubleshooting module after it is studied.
