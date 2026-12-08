# Phase 7 — Advanced Security Troubleshooting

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
1. Prove traffic steering or SaaS API coverage before evaluating a detector.
2. Confirm feature entitlement, supported content, application, protocol and direction.
3. Verify TLS inspection, certificate trust, API authorisation or other prerequisites.
4. Confirm effective identity, group membership, destination, activity and policy scope.
5. Review classification, file labels, hash, parser and inspection result.
6. Distinguish detection, verdict, alert, notification and enforcement.
7. Review Monitor/Allow/Warn/Block action, policy precedence and exceptions.
8. Correlate timestamps, event IDs, endpoint, identity and network evidence.
9. Use synthetic/benign test data; never expose secrets in notes or tickets.

## Module playbooks
- [Module 2 — File Inspection troubleshooting](../Module%202%20-%20File%20Inspection%20and%20Content%20Analysis/troubleshooting/README.md)
- [Module 5 — AI Guardrails troubleshooting](../Module%205%20-%20AI%20Guardrails/troubleshooting/README.md)
