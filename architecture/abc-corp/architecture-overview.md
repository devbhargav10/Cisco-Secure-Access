# ABC Corp Architecture Overview

Illustrative scenario, not a deployment.

```mermaid
flowchart TB
 subgraph Branches
  D[Delhi LAN] --> DR[Edge router/firewall]
  M[Mumbai LAN] --> MR[Edge router/firewall]
 end
 DR -- Site IPsec --> SA[Cisco Secure Access]
 MR -- Site IPsec --> SA
 AD[Active Directory groups] --> Sync[Provisioning]
 Entra[Entra ID, configured IdP] --> Auth[Federated auth]
 Sync --> SA
 Auth --> SA
 Remote[Remote Windows users] --> Client[Secure Client ZTA]
 Client --> SA
 SA --> SWG[SWG via configured steering]
 SA --> RC[Resource Connector Group]
 RC --> HR[HR Portal 10.10.10.50:443]
 SA --> Internet[Internet/SaaS]
```

| User group | HR Portal | Finance app | Web |
|---|---|---|---|
| HR | Allow | Deny unless approved | SWG if steered |
| Finance | Deny | Allow | SWG if steered |
| IT | Explicit approval | Explicit approval | SWG if steered |
| Contractor | Scoped temporary access | Deny | Defined policy |

Branch IPsec is network connectivity. Remote ZTA is app-scoped. Connector reachability, policy and application authorization are distinct.