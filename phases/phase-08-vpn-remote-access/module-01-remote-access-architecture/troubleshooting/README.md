# Module 1 — Remote Access VPN Troubleshooting

A green client status is not proof that DNS, routing, authorization or the destination application works.

## End-to-end decision tree

```mermaid
flowchart TD
 A[VPN problem reported] --> B{Client and profile present?}
 B -->|No| C[Check install, VPN module, XML, OS support and permissions]
 B -->|Yes| D{VPN endpoint resolves and is reachable?}
 D -->|No| E[Check DNS, captive portal, local firewall and FQDN/region]
 D -->|Yes| F{Tunnel established?}
 F -->|No| G[Check protocol, certificates, time and authentication]
 F -->|Yes| H{Expected VPN IP assigned?}
 H -->|No| I[Check region, pool, profile assignment and exhaustion]
 H -->|Yes| J{DNS resolves destination correctly?}
 J -->|No| K[Check DNS mode, resolver, suffix and split-DNS match]
 J -->|Yes| L{Forward route and policy permit traffic?}
 L -->|No| M[Check steering, routes, access policy and firewall]
 L -->|Yes| N{Return route to VPN pool exists?}
 N -->|No| O[Fix NTG route, customer routing, NAT or asymmetric path]
 N -->|Yes| P{Application responds?}
 P -->|No| Q[Check service health, port, host firewall and app logs]
 P -->|Yes| R[Correlate logs and close with evidence]
```

## Symptom-based checks

### 1. VPN profile missing or VPN option unavailable
- Confirm Cisco Secure Client installation and that the VPN module is included/enabled.
- Confirm the correct VPN XML profile is deployed to the OS-specific profile directory.
- Check endpoint permissions, management deployment status, client version and OS support.
- Do not confuse the Secure Access module profile (such as OrgInfo.json) with the VPN XML connection profile. They serve different client modules.

### 2. VPN FQDN does not resolve or connection cannot start
- Check DNS response for the organization's VPN FQDN.
- Check captive portals and restricted guest networks.
- Check local firewall and upstream egress filtering.
- Confirm region-specific FQDN/profile and region availability.
- Check system clock and certificate validity where applicable.

### 3. Authentication fails
- **SAML:** IdP application, metadata, signing certificate, reply/redirect details, MFA and returned username/UPN/email.
- **RADIUS:** server reachability from the relevant region, shared secret, username format, MFA and server logs.
- **Certificate:** CA chain/trust, purpose/EKU, expiry, revocation, private key and mapped identity field.
- **Multiple certificates:** determine which certificate supplies the user or machine identity.

Identify the configured authentication method first. Do not troubleshoot all methods at once.

### 4. Tunnel connects but address is missing or unexpected
- Confirm an IP pool is assigned to the profile in the selected region.
- Check region/pool status, available address capacity and concurrent sessions.
- Check IPv4/IPv6 compatibility and pool overlap with local, branch, cloud or data-center networks.
- Confirm assigned address and policy scope.

### 5. VPN connects but private application times out
1. Resolve the destination name and record the returned address.
2. Confirm destination traffic is included in tunnel steering.
3. Confirm endpoint route sends traffic through VPN when expected.
4. Confirm customer firewall permits VPN-pool source to application destination/service.
5. Confirm NTG health and route availability.
6. Confirm customer network has a return route to the VPN client pool.
7. Check NAT and asymmetric routing.
8. Test application service from a trusted host in the destination network.
9. Correlate firewall, router, VPN and application logs by timestamp and 5-tuple.

A missing return route is a common architecture-level cause of one-way traffic.

### 6. Internal hostnames fail but IP connectivity works
- Check VPN DNS mode and configured resolver pair.
- Confirm the internal DNS server is reachable through the intended path.
- Check search suffix, FQDN and split-DNS name matching.
- Record which interface carried the query and which resolver answered.
- Confirm the DNS server has a valid return path where required.

### 7. Some applications work but others fail
- Review split-tunnel source/destination exceptions.
- Check additional ports, protocols and server-initiated flows used by the affected application.
- Confirm traffic is not unexpectedly sent outside VPN.
- Check MTU/fragmentation, proxy settings, firewall rules and application dependencies.

### 8. Performance is poor or sessions reset
- Measure client-to-region latency, loss and jitter.
- Record selected region and negotiated protocol.
- Check UDP reachability where DTLS is configured, MTU, fragmentation and packet loss.
- Check endpoint CPU, Wi-Fi and ISP path.
- Review pool capacity, region health, session/idle timeout and failover events.

Do not change MTU, protocol or region blindly. Capture a baseline and change one variable at a time.

### 9. Machine tunnel fails before user login
- Verify machine certificate and private-key availability to the VPN service.
- Confirm issuing CA trust and certificate identity mapping to the endpoint-device record.
- Verify machine-tunnel profile/client configuration.
- Check reachability of required DNS, domain, management and certificate services.
- Confirm machine access policy permits only necessary pre-logon services.
- Validate user-tunnel replacement and machine-tunnel re-establishment behavior.

### 10. Regional failover causes disconnection
- Identify failed and surviving regions.
- Confirm alternate region is enabled and has a valid profile/IP pool.
- Confirm surviving pool has capacity for normal plus failover load.
- Verify routes, firewall policy, DNS and RADIUS reachability in the alternate region.
- Check whether session reset is expected.
- Verify application-site resilience separately from VPN-region resilience.

## Evidence collection checklist

Capture sanitized, timestamped evidence:
- Test identity and endpoint/device ID.
- Secure Client version, OS, active modules and VPN profile.
- VPN FQDN, selected region, protocol and connection timestamps.
- Authentication method/result and relevant IdP/RADIUS/certificate evidence.
- Assigned VPN IP and pool/region.
- DNS query, resolver, response and destination IP.
- Route lookup and tunnel steering decision.
- Source/destination IP, protocol and port (5-tuple).
- NTG/tunnel status, route advertisement and customer return route.
- Firewall allow/deny logs and application-side logs.
- Session reset, timeout or failover event.

Never commit passwords, shared secrets, private keys, session cookies, access tokens, customer identifiers or unredacted production network diagrams.

## ABC Corp exercises

1. **Connected, HR portal times out:** Compare ZTA and VPN paths. Confirm intended access method, then validate DNS, route, policy and return path.
2. **Machine tunnel works, user tunnel fails:** Separate machine-certificate identity from user SAML/RADIUS identity. Check user mapping and policy.
3. **Delhi users work, Mumbai users fail:** Compare regional pool assignment, DNS mapping, RADIUS reachability, NTG routes and firewall return paths.
4. **Small transfers work, large uploads stall:** Investigate MTU, fragmentation and packet loss before changing policy.
5. **Tunnel works after login but not before login:** Verify machine certificate, endpoint-device identity, pre-logon profile and narrow infrastructure permissions.

## Operational rule

Troubleshoot by layer: endpoint/profile → DNS/reachability → protocol/tunnel → authentication/identity → address pool → steering → route/return path → policy/firewall → application. Prove each layer with evidence before moving to the next.
