# Module 1 — Private access and Resource Connectors

Define private resources by correct FQDN/IP, protocol and port. Connector health alone does not prove application health. Connector groups and placement affect availability/reachability. Private access policies should grant application-specific access based on identity/context. DNS, routes, firewall rules, listeners, certificates and return traffic all matter.

```mermaid
flowchart LR
 U[Remote user] --> SA[Secure Access policy]
 SA -->|Permitted app flow| RC[Resource Connector]
 RC --> APP[Private application]
 APP --> RC --> U
 SA --> LOG[Access event]
```