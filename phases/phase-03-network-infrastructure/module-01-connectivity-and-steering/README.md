# Module 1 — Connectivity and traffic steering

Key points:
- A tunnel being up does not prove required application traffic traverses it.
- Validate routes, traffic selectors/scope, DNS, return path, MTU and policy.
- Branch connectivity and remote-user steering are different design concerns.
- IPsec protects network traffic; it does not itself authorise an application.
- Test control-plane status and end-to-end data-plane traffic.

```mermaid
flowchart LR
 LAN[Branch LAN] --> GW[Branch gateway]
 GW -->|IPsec tunnel| SA[Secure Access]
 SA --> POL[Policy and inspection]
 POL --> DEST[Internet / permitted destination]
```