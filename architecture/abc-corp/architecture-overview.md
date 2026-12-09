# ABC Corp Architecture Overview

> Illustrative logical design only. Validate actual product capabilities, configuration and traffic path against the tenant and current Cisco documentation.

```mermaid
flowchart TB
  subgraph Branches
    Delhi[Delhi LAN] --> DFW[Delhi edge firewall/router]
    Mumbai[Mumbai LAN] --> MFW[Mumbai edge firewall/router]
  end
  DFW -- Site-to-site IPsec network tunnel --> SA[Cisco Secure Access]
  MFW -- Site-to-site IPsec network tunnel --> SA
  AD[Active Directory users and groups] --> DirSync[Directory synchronization]
  DirSync --> Entra[Microsoft Entra ID]
  Entra --> Provision[SCIM provisioning, if configured]
  Entra --> Federation[Federated authentication]
  Provision --> SA
  Federation --> SA
  Remote[Remote Windows user] --> Client[Secure Client / Zero Trust Access]
  Client --> SA
  SA --> SWG[SWG for eligible steered internet traffic]
  SA --> RC[Resource Connector Group]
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

## Identity lifecycle: HR-to-Finance mover

The following is an intended control sequence for the fictional ABC Corp environment. It is a validation design, not evidence of an implemented workflow.

```mermaid
sequenceDiagram
  actor HR as HR / Manager
  participant Directory as Active Directory
  participant Sync as Provisioning / Group Sync
  participant SA as Cisco Secure Access
  participant App as Business Applications
  actor User as Employee

  HR->>Directory: Approve role change HR to Finance
  Directory->>Directory: Remove HR group, add Finance group
  Directory->>Sync: Publish updated membership
  Sync->>SA: Update user and group context
  SA->>SA: Re-evaluate applicable access policy
  User->>SA: Request HR Portal
  SA-->>User: Deny according to updated policy
  User->>SA: Request Finance application
  SA->>App: Forward only if Finance policy allows
  App->>App: Apply application-side authorization
  App-->>User: Return application result
  Note over HR,App: Review existing sessions, tokens and app entitlements separately
```

## Important distinctions

- Branch IPsec network tunnels can route private and internet-bound traffic, depending on configuration. They are not the same as Resource Connector Groups.
- Resource Connector Groups provide Zero Trust Access connectivity to configured private resources. They require outbound connectivity from the organization's network and expose the private resources configured for access.
- Remote Zero Trust Access can be client-based or browser-based for supported private resources. It is not identical to broad network VPN access.
- A healthy connector does not prove the target application's DNS, route, port, listener or application authorization is healthy.
- AD group synchronization and Entra federation are separate responsibilities in this example.
- Removing a group membership does not by itself prove that existing sessions, tokens or application-side entitlements have been revoked. Validate each layer.

## Validation notes

Before implementation, verify connector group placement, region, supported platform/version, capacity, redundancy and private-resource assignment against the current Cisco documentation. Keep the fictional IP address and user counts out of any real deployment until replaced with approved environment data.
