# Phase 7 — Advanced Security troubleshooting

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

## Investigation sequence
1. Prove the traffic steering or SaaS API path.
2. Confirm feature entitlement, supported application, content, protocol and direction.
3. Verify TLS inspection, certificate trust, API authorisation and other prerequisites.
4. Confirm effective identity, group membership, destination, activity and rule scope.
5. Review classification, file labels, hash, parser, detector and inspection result.
6. Distinguish detection, verdict, alert, notification and enforcement.
7. Check action, rule precedence, exceptions and bypass paths.
8. Correlate timestamps, event IDs, endpoint, identity and network evidence.
9. Use synthetic/benign test data; do not expose secrets in notes or tickets.

## Module playbooks
- [Module 2 — File Inspection troubleshooting](../module-02-file-inspection-content-analysis/troubleshooting/README.md)
- [Module 5 — AI Guardrails troubleshooting](../module-05-ai-guardrails/troubleshooting/README.md)
