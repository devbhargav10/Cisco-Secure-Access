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
