# Phase 5 — Internet Security Troubleshooting Playbook

## Universal workflow

```mermaid
flowchart TD
  A[User reports internet security issue] --> B{Traffic reaches Secure Access?}
  B -->|No| C[Check PAC, client, tunnel, routing, DNS and bypass]
  B -->|Yes| D{Correct inspection applied?}
  D -->|No| E[Check service scope, TLS decryption, certificates and exclusions]
  D -->|Yes| F{Policy result expected?}
  F -->|No| G[Check identity, destination, rule scope, action and precedence]
  F -->|Yes| H[Review events, reports and reproduce]
```

## Incident record template

- User / group:
- Endpoint / OS:
- Location / branch:
- Connection method:
- Destination / URL:
- Timestamp and timezone:
- Expected result:
- Actual result:
- Traffic-path evidence:
- Inspection/decryption evidence:
- Matched policy/action:
- Event/report reference:
- Root cause:
- Remediation:
- Retest result:

## Escalation readiness

Capture a narrow time window, exact user and destination, connection method, relevant event IDs, endpoint proxy/DNS/certificate observations, and steps to reproduce. Redact credentials and sensitive user data.
