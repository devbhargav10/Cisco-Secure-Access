# Module 9 — Enterprise Deployment and Final Assessment — Troubleshooting

## Deployment readiness review
- Traffic inventory and steering coverage are documented for branches, remote users and roaming devices.
- DNS, TLS inspection, proxy/PAC, identity and bypass dependencies have owners.
- Policy has positive and negative test cases.
- Monitoring, exception ownership and change approval are defined.
- Rollback steps are tested and do not depend on the same failed path.

## Decision tree
```mermaid
flowchart TD
 A[Production rollout issue] --> B{Only one user or broad impact?}
 B -->|One user| C[Compare identity, endpoint and assigned policy]
 B -->|Broad impact| D[Check shared steering, DNS, TLS or service dependency]
 C --> E[Reproduce with controlled test]
 D --> E
 E --> F{Root cause and rollback known?}
 F -->|No| G[Pause expansion, collect evidence and escalate]
 F -->|Yes| H[Apply scoped change under approval]
 H --> I[Retest allow, deny and monitoring cases]
 I --> J[Document outcome and update runbook]
```

## Incident handover
Include impact, affected populations, first/last occurrence, changes made, evidence IDs, current workaround, rollback status, owner and next review time. Never label a proposed fix as verified until retested.
