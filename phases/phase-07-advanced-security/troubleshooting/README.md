# Phase 7 — Advanced security troubleshooting

```mermaid
flowchart TD
 A[Expected security outcome missing] --> B{Activity in coverage?}
 B -->|No| C[Check steering, connector, API integration]
 B -->|Yes| D{Could content be inspected?}
 D -->|No| E[Encryption, format, size, parser support]
 D -->|Yes| F{Detection matched?}
 F -->|No| G[Classification, labels, signature, scope]
 F -->|Yes| H{Enforcement configured?}
 H -->|No| I[Monitor / allow / warn]
 H -->|Yes| J[Enforcement point and event evidence]
```

For DLP, identify real-time vs SaaS API path; check identity/app/activity scope; TLS/API prerequisites; classification and file-label match; format/size/nesting support; encrypted-content handling; configured action; and correct report/event timestamp.

Collect timestamp/time zone, redacted user, device, destination/app, activity, file type/size, matched rule, action, event ID, policy version and connector/API health. Never commit credentials or sensitive samples.