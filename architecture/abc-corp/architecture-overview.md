# ABC Corp Architecture Overview

> Illustrative logical design only. Validate actual product capabilities, configuration and traffic path against the tenant and current Cisco documentation.

```mermaid
flowchart TB
  subgraph Branches
    Delhi[Delhi LAN] --> DFW[Delhi edge firewall/router]
    Mumbai[Mumbai LAN] --> MFW[Mumbai edge firewall/router]
  end
  DFW -- Site-to-site IPsec --> SA[Cisco Secure Access]
  MFW -- Site-to-site IPsec --> SA
  AD[Active Directory groups] --> Provision[Provisioning / group sync]
  Entra[Entra ID configured IdP] --> Federation[Federated authentication]
  Provision --> SA
  Federation --> SA
  Remote[Remote Windows user] --> Client[Secure Client / private access]
  Client --> SA
  SA --> SWG[SWG for eligible steered web traffic]
  SA --> RC[Resource Connector group]
  RC --> HR[HR Portal 10.10.10.50:443]
  SA --> Web[Internet and SaaS]
```

## Role access matrix

| Persona | HR Portal | Finance application | Internet |
|---|---|---|---|
| HR | Allow by scoped policy | Deny by default | SWG when eligible and steered |
| Finance | Deny by default | Allow by scoped policy | SWG when eligible and steered |
| IT | Explicit approved access | Explicit approved access | Defined enterprise policy |
| Contractor | Temporary, narrow access | Deny unless approved | Defined enterprise policy |

## Important distinctions
- Branch IPsec provides network connectivity; it does not automatically grant application authorization.
- Remote ZTNA is intended to scope access to defined applications; it is not identical to broad network VPN access.
- A healthy connector does not prove the target application, DNS, port or application authorization is healthy.
- AD group synchronization and Entra federation are separate responsibilities in this example.
