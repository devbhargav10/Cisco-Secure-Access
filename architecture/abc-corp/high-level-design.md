# ABC Corp — High-Level Design (HLD)

```mermaid
flowchart TB
 subgraph Branches[ABC Corp branches]
  A[Branch A users and LAN]
  B[Branch B users and LAN]
 end
 R[Remote users / managed endpoints]
 subgraph Cloud[Cisco Secure Access]
  ID[Identity and policy]
  SWG[Secure Web Gateway]
  ZT[Private access policy]
  LOG[Reports and events]
 end
 subgraph Private[ABC private network]
  RC[Resource Connector group]
  HR[Private HR portal]
  AD[Active Directory]
 end
 A -->|IPsec| ID
 B -->|IPsec| ID
 R -->|Supported remote steering| ID
 ID --> SWG
 ID --> ZT
 ZT --> RC --> HR
 AD -. identity / group context .-> ID
 SWG --> WEB[Internet destinations]
 ID --> LOG
 SWG --> LOG
 ZT --> LOG
```

Design intent: branch connectivity uses IPsec; HR is a private resource reached through RC; HR group plus explicit resource policy governs HR access; internet browsing uses SWG where traffic steering is enabled. Remote-user method must be selected and validated separately.

Trust boundaries: endpoint-to-cloud, cloud-to-private network via RC, directory-to-policy context, and SWG-to-internet.