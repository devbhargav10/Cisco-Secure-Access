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
