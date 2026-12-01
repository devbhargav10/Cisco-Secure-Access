# Module 2: IPsec Network Connections

Branch-to-cloud connectivity is commonly modeled as an IPsec site connection. This is network connectivity and differs from remote-user ZTNA. Confirm supported tunnel design, parameters, peer requirements, redundancy and routing from current Cisco docs and edge-vendor docs before configuring.

```mermaid
sequenceDiagram
 participant LAN as Branch LAN
 participant Edge as Branch edge
 participant WAN as Internet/WAN
 participant SA as Secure Access cloud
 LAN->>Edge: Traffic for configured destination
 Edge->>WAN: Encrypted IPsec tunnel traffic
 WAN->>SA: Tunnel transport
 SA->>SA: Apply configured network/security controls
 SA-->>WAN: Return traffic
 WAN-->>Edge: Encrypted return path
 Edge-->>LAN: Deliver response
```

## Design notes
- Confirm peer IP and local/remote networks.
- Review tunnel and routing options supported for the deployment.
- Ensure firewall/NAT permits required protocol and ports.
- Confirm routes and return path.
- Plan redundancy and failover test.
- Capture expected traffic and failure evidence.
