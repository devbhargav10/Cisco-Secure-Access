# Module 1: Network Prerequisites

## Inventory
For each branch record LAN CIDRs, overlapping ranges, edge device/platform, WAN/ISP, public peer IP, NAT, firewall, routing, DNS resolvers, MTU constraints, required applications and owners. These are discovery fields; exact Cisco ports/protocols and tunnel requirements must be checked against current official documentation.

## Path concept
```mermaid
flowchart LR
 BranchLAN[Branch LAN] --> Edge[Edge router/firewall]
 Edge --> ISP[Internet/WAN]
 ISP --> Cloud[Secure Access service]
 Cloud --> Destination[Internet or configured private access path]
```

## Prerequisite questions
- Are any branch or private application CIDRs overlapping?
- Is the peer reachable and public address stable/known?
- What routing and return path will be used?
- What is NAT/firewall policy?
- Which DNS resolvers and internal zones are required?
- What MTU/fragmentation risks exist?
- What test destination and rollback are available?


## Consolidated connectivity and traffic-path checks

A tunnel reporting UP confirms only part of the control/connectivity state. Validate actual data-plane traffic, route selection, traffic selectors or steering scope, NAT, return path, DNS resolution, MTU/fragmentation and the destination's response. Branch connectivity and remote-user steering are separate design concerns. IPsec protects a network path; it does not authorize access to an application.

```mermaid
flowchart TD
 A[User or branch traffic] --> B{Correct path selected?}
 B -->|No| C[Check route, steering, PAC/client and bypass]
 B -->|Yes| D{Tunnel or service path healthy?}
 D -->|No| E[Check peer, IKE/IPsec, firewall and NAT]
 D -->|Yes| F{Destination reachable?}
 F -->|No| G[Check DNS, route, MTU, return path and listener]
 F -->|Yes| H[Check policy decision and event evidence]
```
