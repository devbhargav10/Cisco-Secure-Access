# Traffic steering and inspection

Before investigating why a security engine missed traffic, prove that traffic traversed the intended enforcement point.

Potential steering methods include branch tunnels, endpoint clients, proxy settings and supported private-access connectors. Do not assume all traffic types use the same path.

```mermaid
flowchart LR
 U[User / endpoint] --> S[Traffic steering]
 S --> C[Cisco Secure Access]
 C --> W[Web policy and inspection]
 W -->|Allow| I[Internet destination]
 W -->|Deny| B[Block]
 W --> R[Events and reports]
```

Coverage checks: identity mapping, protocol/destination support, TLS inspection prerequisites, exclusions/bypasses, split tunnel behaviour, and event evidence.