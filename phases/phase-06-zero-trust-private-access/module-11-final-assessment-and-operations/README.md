# Lesson 11 — Final Enterprise Assessment and Operational Review


## Five incident assessment

Use the same five-part response for each incident: likely cause, evidence to collect, isolation steps, remediation and retest.

### Incident 1 — Unauthorized HR access
Rahul belongs to Finance but can access the HR Portal.
Investigate group membership at the identity source, provisioning state, duplicate/mismatched identities, broad allow rules, rule order, source/destination matching and access events.

### Incident 2 — Connector healthy, application unavailable
The connector appears online but the HR Portal does not load.
Check resource address/port, connector-side DNS, route, internal firewall, TCP connectivity, server listener and application health. Connector health alone is not end-to-end application health.

### Incident 3 — Contractor browser access fails
Check that browser-based access is enabled for the resource, the correct remote-access URL is configured and distributed, the app uses compatible HTTP/HTTPS behavior, identity and access rules match, and session constraints are understood.

### Incident 4 — Mumbai branch cannot access the application
Other users can access the application.
Check Mumbai tunnel state, routing/advertisements, firewall rules, source network, resource path and policy scope. Compare with a working branch or remote path.

### Incident 5 — Leaver retains access
Disable/restrict the identity and revoke applicable sessions/tokens as immediate containment. Do not begin by deleting the Secure Access record. Check provisioning/deprovisioning status, actual user record, session invalidation and application authorization. Do not simply wait for SCIM while access remains possible.

## Offboarding sequence

1. Disable the user's Entra ID account to prevent new authentication.
2. Revoke active sessions and applicable tokens.
3. Apply immediate access restrictions where necessary.
4. Verify existing browser sessions no longer access resources.
5. Review SCIM/provisioning logs and Secure Access user state.
6. Verify denial at Secure Access and at the application.
7. Complete deprovisioning according to the organization's lifecycle process.

## Completion criteria

You can trace client-based and browser-based private access, explain Resource Connector and Connector Group roles, design least-privilege rules, distinguish branch IPsec from remote ZTA paths, and investigate identity, policy, connector, network and application failures.


## Operational lifecycle diagram
```mermaid
flowchart TD
 A[Approved access request] --> B[Verify identity and group source]
 B --> C[Define private resource and connection method]
 C --> D[Place and validate connector group]
 D --> E[Create least-privilege private access rule]
 E --> F[Positive and negative access tests]
 F --> G[Monitor events and connector health]
 G --> H[Periodic access review]
 H --> I{Mover or leaver event?}
 I -->|Mover| J[Remove old role access, add approved new access, retest]
 I -->|Leaver| K[Disable identity, revoke sessions, restrict access, verify]
 J --> G
 K --> L[Complete deprovisioning and evidence]
```
