# Module 1 — Secure Access foundations

**Learning coverage completed.**

- Cisco Secure Access is a cloud-delivered security platform.
- SASE/SSE describe architecture/service models; SWG, CASB, ZTNA and DLP are capabilities.
- Zero Trust avoids implicit trust based only on network location.
- Access decisions consider identity, context, resource and policy.
- Authentication proves identity; authorisation determines permitted access.

```mermaid
flowchart LR
 U[User and device] --> ID[Identity and context]
 U -->|Steered traffic| S[Secure Access]
 S --> P[Policy decision]
 ID --> P
 P -->|Permit| R[Internet or private resource]
 P -->|Deny| X[Block]
 P --> L[Logging]
```

See the fundamentals directory for consolidated concepts.