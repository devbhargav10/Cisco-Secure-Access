# Phase 6 — Private Access Troubleshooting Playbook

```mermaid
flowchart TD
  A[Private application access failure] --> B{Identity and authentication correct?}
  B -->|No| C[Investigate IdP, MFA, account and provisioning]
  B -->|Yes| D{Private Access Rule permits request?}
  D -->|No| E[Check group, source, destination, posture and rule order]
  D -->|Yes| F{Correct access path selected?}
  F -->|No| G[Check Secure Client, browser URL or branch tunnel]
  F -->|Yes| H{Connector can reach target?}
  H -->|No| I[Check connector health, DNS, routing and firewall]
  H -->|Yes| J[Check server listener, TLS and application health]
```

## Incident record template

- User / group:
- Endpoint / location:
- Access method:
- Private resource:
- Configured destination / port:
- Expected policy:
- Actual result:
- Authentication evidence:
- Provisioning/group evidence:
- Rule match/action:
- Client/browser/tunnel evidence:
- Connector health:
- DNS/routing/firewall evidence:
- Server/application evidence:
- Root cause:
- Remediation:
- Retest:

## Offboarding safety reminder

Disable/restrict the identity and revoke applicable sessions/tokens first. Verify access is actually terminated before completing deprovisioning. Do not rely on SCIM delay alone as an access-control mechanism.
