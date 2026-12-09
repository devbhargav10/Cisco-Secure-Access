# Platform and security model

Cisco Secure Access is a cloud-delivered Security Service Edge platform for users, devices, branches, internet destinations, SaaS applications and supported private resources. Depending on package, region and configuration, capabilities can include SWG, CASB, ZTNA, FWaaS, DNS security, threat/IPS controls, DLP, RBI, VPNaaS, AI Guardrails and observability. Not every feature is included in every package, and not every feature follows the same traffic path or enforcement model.

Core principles:
- SASE/SSE are service/architecture models, not single features.
- Zero Trust avoids implicit trust based only on network location.
- Least privilege grants only required resource access.
- Defence in depth combines identity, network controls, inspection, endpoint signals and monitoring.
- Observe and tune policy before broad enforcement where practical.

```mermaid
flowchart LR
 A[Identity and device context] --> P[Policy decision]
 N[Traffic steering] --> I[Inspection services]
 I --> P
 P -->|Permit| D[Internet or private resource]
 P -->|Deny| X[Block or restrict]
 P --> L[Logs and reports]
 L --> O[Operations and tuning]
 O --> P
```

Conceptual model only: not every product feature follows one identical inline path.