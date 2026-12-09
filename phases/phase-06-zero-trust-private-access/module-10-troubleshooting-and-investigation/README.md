# Lesson 10 — Real-World Troubleshooting and Incident Investigation


## Structured workflow

1. **User and identity:** Is the user authenticated and provisioned correctly?
2. **Private access policy:** Is the user allowed to reach this resource?
3. **Endpoint and traffic steering:** Is the client or browser using the intended access method?
4. **Connector and network path:** Is the assigned connector healthy and able to reach the server?
5. **Application:** Is the server listening and is the application functioning?

Use evidence to decide which layer to investigate. This is not a rigid order that every incident must follow.

## Troubleshooting matrix

| Incident | Investigation |
|---|---|
| User cannot authenticate | IdP, SAML/OIDC, MFA, identity status |
| Authenticated but denied | Group membership, rule matching and rule order |
| Connector healthy but app unavailable | DNS, routing, firewall, server port |
| FQDN fails but IP works | Internal DNS and resource configuration |
| TCP timeout | Routing, firewall drops and server availability |
| TCP reset | Server service or firewall rejection |
| TLS certificate error | Certificate chain, hostname and trust |
| Browser-based access fails | HTTP/HTTPS compatibility, URL, host header and policy |
| One branch cannot access | Branch tunnel, route advertisement, firewall and policy |
| Remote user cannot access | Secure Client, ZTA configuration, resource and connector path |
| Finance accesses HR Portal | Incorrect membership, broad allow and policy order |
| Leaver retains access | Disablement, provisioning, sessions and application authorization |

## Evidence

Correlate user and device identity, requested resource, connection method, policy result, connector status, DNS and routing tests, firewall evidence, server listener state and application response.

A healthy connector does not prove that the target application is healthy.


## Browser-based ZTA event correlation (current operational note)
For browser-based ZTA, Cisco's Events report distinguishes authorization records (**ZTA Clientless**) from TCP connection lifecycle records (**ZTA Clientless Flow**). Related records share an Event ID. One application session can use several TCP connections, each with its own establishment/termination records. A connection termination timestamp is not necessarily the user's application logout time. Use the documented current log format (version 10 or later for the cited flow fields) and correlate Event IDs rather than adding connection durations together.

```mermaid
sequenceDiagram
 participant U as Browser user
 participant SA as Secure Access
 participant APP as Private application
 participant LOG as Events report
 U->>SA: Request clientless private resource
 SA->>SA: Authorize identity and resource
 SA-->>LOG: ZTA Clientless authorization record
 SA->>APP: Establish one or more TCP connections
 APP-->>SA: Application traffic
 SA-->>LOG: ZTA Clientless Flow Connected / Disconnected records
 Note over LOG: Correlate related records by Event ID
 Note over U,APP: TCP termination is not necessarily application logout
```
