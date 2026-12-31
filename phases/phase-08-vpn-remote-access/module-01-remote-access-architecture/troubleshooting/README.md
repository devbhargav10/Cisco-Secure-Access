# Module 1 — Remote Access VPN Troubleshooting

A green Cisco Secure Client VPN status proves only that a session was established. Diagnose identity, steering, DNS, forward routing, return routing, policy and application health as separate layers.

## 1. End-to-end decision tree

```mermaid
flowchart TD
 A[User reports VPN or application issue] --> B{Correct client module and profile?}
 B -->|No| C[Check Secure Client version, VPN module, XML profile, OS support]
 B -->|Yes| D{VPN FQDN resolves and is reachable?}
 D -->|No| E[Check DNS, captive portal, local firewall, egress and region]
 D -->|Yes| F{Tunnel established?}
 F -->|No| G[Check protocol, certificate trust, time, SAML/RADIUS and client logs]
 F -->|Yes| H{Expected region and client IP assigned?}
 H -->|No| I[Check profile-region mapping, IP pool, capacity and IP mode]
 H -->|Yes| J{Authentication identity matches provisioned identity?}
 J -->|No| K[Check SAML NameID/claim, UPN/email mapping, RADIUS username or certificate field]
 J -->|Yes| L{Destination DNS resolves correctly?}
 L -->|No| M[Check DNS mode, regional/custom resolver, suffix and split-DNS match]
 L -->|Yes| N{Traffic is steered into VPN?}
 N -->|No| O[Check full/split tunnel rules, exclusions, proxy and local-LAN settings]
 N -->|Yes| P{Forward route and policy permit traffic?}
 P -->|No| Q[Check access policy, NTG route, firewall and service object]
 P -->|Yes| R{Return route to VPN client pool exists?}
 R -->|No| S[Check customer route, NTG, NAT and asymmetric path]
 R -->|Yes| T{Application responds?}
 T -->|No| U[Check service health, port, host firewall and application logs]
 T -->|Yes| V[Correlate evidence and close]
```

## 2. Symptom-based checks

### A. VPN profile missing or VPN option unavailable
- Confirm Cisco Secure Client is installed with the VPN module.
- Confirm the client version and operating system are supported for the configured profile.
- Verify the intended VPN XML profile is deployed to the correct OS-specific profile location.
- Check endpoint permissions, management deployment status and profile ownership.
- Do not confuse VPN XML with other Secure Client module configuration files such as ZTA or OrgInfo-related files; they serve different modules.

### B. VPN FQDN does not resolve or the connection cannot start
- Query the configured VPN FQDN and record resolver, response and timestamp.
- Check captive portal state, public DNS availability and local resolver configuration.
- Check local firewall and upstream egress restrictions for the configured VPN protocol.
- Confirm region/profile selection and service availability.
- Check endpoint clock and certificate validity where applicable.

### C. Tunnel negotiation fails
- Confirm which protocol is enabled and selected: TLS/DTLS or IKEv2.
- Check client logs for negotiation, trust, certificate, timeout and transport errors.
- Verify outbound firewall/NAT behavior for the selected transport; do not assume TCP reachability proves datagram transport is available.
- Check system time, CA chain, certificate purpose/EKU, expiry and revocation behavior.
- Capture a baseline before changing protocol, MTU or region.

### D. Authentication fails
Troubleshoot only the configured method first.

- **SAML:** verify the VPN SAML application, SP/IdP metadata, signing certificate, required URLs/claims, NameID/username, MFA result, re-authentication settings and endpoint browser mode.
- **RADIUS:** verify System IP Pool reachability from the selected region, server IP/port, shared secret, username format, authentication/authorization port consistency, MFA and RADIUS logs.
- **Certificate:** verify CA trust, certificate purpose/EKU, private key availability, expiry, revocation and selected identity fields.
- **Combined methods:** establish whether the failure is user authentication, certificate validation, or identity selection when multiple certificates are presented.

A successful SAML login is not proof that the returned identifier matches the Secure Access provisioned user.

### E. Tunnel connects but the assigned address is missing or unexpected
- Confirm the profile has an IP pool assigned for the selected region.
- Check region enablement, pool mapping and available address capacity.
- Verify that the endpoint pool does not overlap with local/home, branch, cloud or data-center networks.
- Confirm IPv4/IPv6 mode compatibility.
- Record the actual assigned address and compare it with expected routes and policy scope.

### F. Tunnel connects but the private application times out
1. Resolve the destination FQDN and record the returned IP and resolver.
2. Confirm the destination is included in VPN traffic steering.
3. Check the endpoint route/interface decision for the destination.
4. Confirm the Secure Access policy permits the expected identity, destination and service.
5. Verify NTG and customer network tunnel status.
6. Check the customer route back to the VPN endpoint client pool.
7. Check stateful firewall, NAT and asymmetric routing.
8. Test the application from a trusted host inside the destination network.
9. Correlate firewall, router, VPN and application logs using timestamp and 5-tuple.

A missing return route commonly produces one-way traffic and timeouts even when the VPN tunnel is healthy.

### G. Internal names fail but IP connectivity works
- Check the VPN profile DNS mode: Default DNS, Tunnel all DNS or Split DNS.
- Verify the configured regional/custom DNS server pair.
- Confirm the internal DNS resolver is reachable through the intended path.
- Check the exact FQDN, suffix/search behavior and split-DNS match.
- Record which interface carried the DNS query and which resolver answered.
- Check the DNS server's own return route where required.

### H. Some applications work but others fail
- Review full/split tunnel default mode and destination/source exceptions.
- Check all required ports and protocols, including server-initiated flows.
- Confirm traffic is not unintentionally bypassing the VPN.
- Check proxy override, local-LAN access and PAC behavior separately from VPN connection proxy settings.
- Investigate MTU/fragmentation, packet loss and application dependencies.

### I. Performance is poor or sessions reset
- Record client-to-region latency, packet loss and jitter.
- Record selected region and negotiated protocol.
- Check UDP/datagram reachability when DTLS is selected.
- Check MTU/fragmentation, endpoint CPU, Wi-Fi and ISP path.
- Review session timeout, idle timeout, pool capacity and regional failover events.
- Do not change MTU, protocol and region simultaneously; change one variable and compare results.

### J. Machine tunnel fails before user sign-in
- Verify machine certificate and private-key availability to the VPN service.
- Confirm issuing CA trust, certificate identifier and endpoint-device record.
- For AD-provisioned machine identities, verify the supported AD Connector version and device authentication property.
- Confirm the machine-tunnel profile and narrowly scoped device policy.
- Check DNS, domain, management and certificate services required before sign-in.
- Validate user-tunnel replacement and machine-tunnel re-establishment behavior.

### K. Regional failover disconnects users
- Identify failed and surviving regions and the reset time.
- Confirm the alternate region is enabled and has the expected profile/pool mapping.
- Validate the surviving region's address capacity against the documented regional and vEDC failure assumptions.
- Verify DNS, RADIUS/System IP Pool reachability, routes and firewall policy from the surviving region.
- Check whether session reset is expected and confirm application-site resilience separately from VPN-region resilience.

### L. AD → Entra → Secure Access user or group is missing
Follow the identity pipeline in order; do not troubleshoot VPN transport until the identity exists and matches.

1. **AD:** confirm the user/group exists, is enabled, has the intended UPN and is in the synchronization scope.
2. **Entra Connect / Cloud Sync:** inspect sync health, scope, attribute flow and export errors.
3. **Entra ID:** confirm the user/group and membership exist in the cloud directory.
4. **Enterprise application:** confirm assignment to the Cisco User Management for Secure Access app and check provisioning scope.
5. **SCIM connection:** test Tenant URL and token; inspect Entra provisioning logs for errors, quarantine, mapping or matching-property problems.
6. **Secure Access:** confirm user and group objects appear and the intended group membership is visible.
7. **Authentication:** compare SAML NameID/username with the provisioned Secure Access userName.
8. **Policy:** confirm the rule references the current group object, not a stale object from a previous provisioning source.

Allow for the documented asynchronous provisioning interval. Entra incremental changes normally run around every 40 minutes and may take up to an hour. Large initial provisioning can take several hours.

**Duplicate or inconsistent identities:** confirm the same users/groups are not concurrently provisioned by both Entra SCIM and the Cisco AD Connector. If changing source, plan policy-object remapping; an identically named group from a new source can be a different identity object.

## 3. Evidence collection checklist

Capture sanitized, timestamped evidence:

- Test identity and endpoint/device identifier.
- Secure Client version, OS, active modules and VPN profile.
- VPN FQDN, selected region, protocol and connection timestamps.
- Authentication method/result and relevant Entra, SAML, RADIUS or certificate evidence.
- Provisioned Secure Access identity, matching identifier and effective group membership.
- Assigned endpoint VPN IP, region and pool.
- DNS query, resolver, response, interface and destination IP.
- Endpoint route/steering decision and source/destination IP, protocol and port (5-tuple).
- NTG/tunnel state, route advertisement and customer return route.
- Firewall allow/deny logs and application-side logs.
- Session reset, timeout or failover event.
- For provisioning incidents: AD sync health, Entra provisioning job status, error details and Secure Access directory state.

Never commit passwords, SCIM tokens, RADIUS shared secrets, private keys, session cookies, customer identifiers or unredacted production network diagrams.

## 4. ABC Corp exercises

1. **Connected, HR portal times out:** confirm the intended ZTA or VPN path, then validate identity, DNS, steering, policy, NTG route and return path.
2. **Delhi works, Mumbai fails:** compare region/pool mapping, DNS resolver, System IP Pool reachability to RADIUS, NTG route and firewall return path.
3. **Machine tunnel works, user tunnel fails:** separate endpoint-device certificate identity from user SAML/RADIUS identity; inspect identity mapping and policy.
4. **Small transfers work, large uploads stall:** investigate MTU, fragmentation, packet loss and proxy behavior before changing policy.
5. **User authenticates but HR policy does not match:** compare SCIM userName, SAML NameID, effective HR group membership and the actual group object referenced by the rule.
6. **AD user exists but Secure Access user is absent:** trace AD → Entra sync → enterprise-app assignment → SCIM provisioning → Secure Access inventory.
7. **User disabled but traffic continues:** verify lifecycle propagation and separately terminate active VPN sessions when immediate revocation is required.

## 5. Operational rule

Troubleshoot in this order:

**Endpoint/profile → VPN FQDN/reachability → protocol/tunnel → authentication → identity match → address pool → DNS/steering → forward route/policy → NTG/firewall → return path → application.**

Prove each layer with evidence before changing configuration. Preserve a before/after record for every approved change.
