# Phase 7 — Advanced Security Troubleshooting

## Universal inspection decision tree
```mermaid
flowchart TD
 A[Security outcome unexpected] --> B{Correct traffic or data path?}
 B -->|No| C[Check steering, tunnel, proxy, connector or API integration]
 B -->|Yes| D{Feature and content supported?}
 D -->|No| E[Check app, file type, direction, size, encryption and limits]
 D -->|Yes| F{Inspection prerequisites met?}
 F -->|No| G[Check TLS decryption, API authorisation and certificates]
 F -->|Yes| H{Identity, destination and activity in scope?}
 H -->|No| I[Check group mapping, rule scope, exclusions and precedence]
 H -->|Yes| J{Detection matched?}
 J -->|No| K[Review classification, detector, extraction and evidence]
 J -->|Yes| L{Expected enforcement configured?}
 L -->|No| M[Monitor / Allow / Warn action]
 L -->|Yes| N[Correlate enforcement point and event]
```

## Cross-module investigation checklist
- Prove traffic steering or SaaS API coverage before evaluating the detector.
- Confirm feature entitlement, supported content and protocol.
- Verify TLS inspection, certificate trust, API authorisation or other prerequisites.
- Confirm effective identity, group membership, destination, activity and direction.
- Review classification, file labels, hash, parser and inspection result.
- Distinguish detection, verdict, alert and enforcement.
- Review Monitor/Allow/Warn/Block action, rule precedence and exceptions.
- Correlate timestamps, event IDs, endpoint, identity and network evidence.
- Use synthetic/benign test data; never expose secrets in notes or tickets.

## Module-specific playbooks
- [Module 2 — File Inspection troubleshooting](module-02-file-inspection-content-analysis/troubleshooting/README.md)
- [Module 5 — AI Guardrails troubleshooting](module-05-ai-guardrails/troubleshooting/README.md)
