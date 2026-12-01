# Module 2: Cisco Secure Access Overview

## Learning goals
Understand the platform at a high level and identify the components that appear in later modules: tenant/org, users/groups, identity integration, network connections, client connectivity, SWG, private access, Resource Connectors, policy and observability.

## Conceptual architecture
```mermaid
flowchart LR
 Admin[Admin] --> Portal[Secure Access administration]
 Identity[Identity provider and provisioning source] --> Service[Secure Access cloud]
 Branch[Branch network] -->|Network connection / IPsec| Service
 Remote[Remote endpoint] -->|Client or supported browser flow| Service
 Service --> Web[Web security / SWG]
 Service --> Private[Private Access policy]
 Private --> Connector[Resource Connector Group]
 Connector --> Resource[Private resource]
 Service --> Logs[Events / reporting]
```

## Component responsibilities
- **Tenant/org:** administrative boundary and configuration context.
- **Identity source/IdP:** directory attributes/groups and authentication integration, depending on configured roles.
- **Network connection:** branch/network connectivity.
- **Secure Client:** endpoint software for supported client-based flows.
- **SWG:** web security controls for covered traffic.
- **Resource Connector:** connector path toward assigned private resources.
- **Policy:** evaluates request against configured conditions and access rules.
- **Events/reports:** evidence for activity and troubleshooting.

## ABC Corp walk-through
Delhi and Mumbai branches connect using planned site IPsec. Remote employees use the selected remote access method. HR Portal is a private resource reachable through the connector path. SWG applies to eligible traffic that is steered. Identity and policy determine authorization, and the application still enforces its own permissions.

## Questions
1. Which component provides network connectivity?
2. Which component reaches private resources from the service?
3. Why can connector status not prove the HR Portal is healthy?
4. Where would you look for policy evidence?

## Source note
Product feature names, licensing, supported client modes, limits and UI paths must be confirmed from current Cisco documentation.
