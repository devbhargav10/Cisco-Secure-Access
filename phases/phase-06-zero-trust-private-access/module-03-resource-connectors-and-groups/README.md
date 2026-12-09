# Lesson 3 — Resource Connectors and Connector Groups


## The connectivity problem

ABC Corp hosts the HR Portal at `10.10.10.50:443`. A remote employee needs access without exposing the application publicly or granting broad network access.

A Resource Connector is a software component deployed in the organization's infrastructure to facilitate Secure Access connectivity to designated private resources.

## Conceptual architecture

```mermaid
flowchart LR
  U[Remote user] --> C[Secure Access cloud]
  C --> G[Assigned Connector Group]
  G --> R1[Resource Connector 1]
  G --> R2[Resource Connector 2]
  R1 --> A[Private HR application]
  R2 --> A
```

The diagram is conceptual. Actual resiliency and traffic distribution depend on Cisco's connector architecture, group configuration and application reachability.

## Connector groups

Multiple connectors can be organized in a group to support resilience and capacity planning. Engineers need to understand:
- How many connectors are needed.
- Where to deploy them.
- Whether each connector can reach every resource assigned to the group.
- CPU load and connector health.
- Upgrade windows and maintenance.
- Capacity growth and failure behavior.

**Important group detail from the course material:** every connector in a group serves all private resources associated with that group. Ensure each connector has the required DNS, routing and firewall access to every assigned resource.

## Connector is not

- An identity provider.
- A general-purpose internet proxy.
- A policy engine.
- A VPN client.

## Deployment considerations

Cisco documentation in the supplied material covers supported deployment options such as VMware, AWS, Azure and Docker, plus provisioning keys, connector image acquisition, group management, monitoring and upgrades. Confirm current support and sizing requirements before deployment.


## Consolidated private-resource connectivity checks

A private-resource definition must match the actual destination name/address, protocol and port. A connector group's health is not proof that the target application is reachable. For each assigned connector, verify DNS resolution, route, firewall permission, target listener, TLS/certificate behaviour and return path. Then separately verify identity/group context, private-access rule scope and application-side authorization. The connector is a connectivity component, not the identity provider or policy decision engine.

```mermaid
flowchart TD
 U[Remote or branch user] --> ID[Identity and device context]
 ID --> POL[Private access policy]
 POL -->|Allowed| SA[Secure Access private path]
 SA --> CG[Assigned connector group]
 CG --> RC[Healthy connector with route]
 RC --> APP[Private application]
 APP --> AUTH[Application authorization]
 POL -->|Denied| DENY[Access denied]
 RC --> EVID[Connector and reachability evidence]
```
