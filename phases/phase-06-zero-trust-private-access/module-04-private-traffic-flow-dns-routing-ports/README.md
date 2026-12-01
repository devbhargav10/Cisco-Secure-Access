# Lesson 4 — Private Application Traffic Flow: DNS, Routing, Ports and Connection Path


## Trace the complete path

A private access request can fail even when the user authenticates and the policy allows access. The connector still needs to resolve the destination where an FQDN is used, route to the target, pass firewall controls and establish the required application port.

## Investigation sequence

1. Confirm the private resource's configured address and port.
2. If an FQDN is used, confirm the connector can resolve the hostname.
3. Confirm the connector's network can route to the private destination.
4. Confirm internal firewalls permit the required protocol and port.
5. Confirm the application server is listening and healthy.
6. Review Secure Access policy and connection evidence.

## Example checks

From an appropriately authorized connector-side or equivalent network test point:

```powershell
Resolve-DnsName hr.abc.internal
Test-NetConnection 10.10.10.50 -Port 443
```

These are examples of diagnostic commands. Run them only from an approved system with the appropriate permissions. A successful test from an administrator workstation does not prove that the connector itself has the same DNS and routing path.

## Interpret evidence carefully

- DNS failure: investigate resolver configuration and zone records.
- No route: investigate routing tables and network path.
- TCP timeout: investigate packet drops, firewall policy, routing and server availability.
- TCP reset: investigate service state or an active rejection.
- HTTP 404/5xx: the network connection may have reached an HTTP service, but the application or requested path may be wrong or unhealthy.
- TLS error: inspect hostname, certificate chain, trust and application configuration.

A missing SYN-ACK alone does not identify which device dropped the packet. Correlate client, connector, firewall and server-side evidence.
