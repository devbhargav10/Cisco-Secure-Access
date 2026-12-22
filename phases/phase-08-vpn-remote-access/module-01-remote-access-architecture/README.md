# Module 1 — Remote Access VPN Architecture

**Status: In progress — lesson draft added 19 December 2026.** This is study material, not evidence of lab practice or live-tenant verification.

## Learning objectives

- Explain remote-access VPN and its security boundaries.
- Trace a Cisco Secure Access VPNaaS connection from endpoint to private resource.
- Distinguish VPNaaS, client-based ZTA, browser-based ZTA and site-to-site network tunnels.
- Explain VPN profiles, authentication, posture, IP pools, regions, traffic steering, DNS and Network Tunnel Groups (NTGs).
- Choose full-tunnel or split-tunnel behavior and plan user versus machine connectivity.
- Troubleshoot a connected tunnel that cannot reach an application.

## 1. What remote-access VPN provides

A remote-access VPN gives an individual endpoint a protected, routed connection over an untrusted network such as home broadband or public Wi-Fi. The tunnel protects traffic in transit. It does **not** automatically authorize every destination reachable through the network.

Cisco Secure Access VPN-as-a-Service (VPNaaS) provides cloud-hosted remote-access VPN connectivity through Cisco Secure Client. It is useful for workflows that require network-level connectivity, including supported server-initiated or peer-to-peer patterns that are not a good fit for application-scoped ZTA sessions.

## 2. Choose the right access pattern

| Pattern | Connectivity model | Typical fit | Important boundary |
|---|---|---|---|
| VPNaaS | Routed VPN from endpoint to Secure Access | Network-level access, server-initiated workflows | Restrict reachable destinations and services |
| Client-based ZTA | Application-specific access using Secure Client | User-initiated access to supported private applications | Does not provide broad network access |
| Browser-based ZTA | Browser-mediated access | Supported web, SSH and RDP use cases | Only supported application types/workflows |
| Site-to-site tunnel / NTG | Routed connectivity between customer network and Secure Access | Branches, data centers, VPNaaS resource reachability | Requires tunnel, routing and return-path design |

VPN is a network connectivity method; ZTA is an application-scoped access method. They can coexist. Choose per workflow. Resource Connector Groups commonly support ZTA application connectivity. NTGs provide routed connectivity for VPNaaS, branch connections and supported ZTA designs. Do not assume a Resource Connector alone provides the routed return path needed by a VPN client pool.

## 3. Reference architecture

This is a conceptual flow. Exact service placement, protocols, profile options and policy behavior depend on current Cisco documentation and tenant configuration.

```mermaid
flowchart LR
 U[Remote endpoint] --> C[Cisco Secure Client VPN module]
 C -->|TLS/DTLS or IKEv2 as configured| P[Secure Access VPNaaS PoP]
 P --> A[Authentication and device checks]
 A --> POL[Identity, posture and access policy]
 POL -->|Permitted routed traffic| N[Network Tunnel Group]
 N --> F[Customer firewall / router]
 F --> R[Private applications and services]
 R --> F --> N --> P --> C
```

### Connection stages

1. Install Cisco Secure Client with the VPN module and deploy the correct VPN XML profile and required trust certificates.
2. The client connects to the organization's VPN FQDN or a configured region-specific FQDN.
3. The client negotiates a configured transport, such as TLS/DTLS or IKEv2.
4. Secure Access assigns an address from an IP pool associated with the selected region/profile.
5. SAML, RADIUS or certificate authentication verifies the user and/or device.
6. Configured posture and access policy controls evaluate the connection.
7. Full/split tunnel settings, DNS and proxy configuration determine traffic handling.
8. Permitted routed traffic reaches the customer network through the appropriate NTG and firewall/router path.
9. Return traffic must have a valid route back to the VPN client pool.
10. Correlate client, authentication, VPN, routing, policy and application evidence.

A successful tunnel proves only that the VPN connection was established. It does not prove that a particular application is reachable or authorized.

## 4. VPN profile building blocks

| Component | Purpose | Design question |
|---|---|---|
| Profile identity | Names the profile and supplies user-facing settings | Which user/device population uses it? |
| Regions and IP pools | Selects service regions and assigns client addresses | Are pools unique, non-overlapping and sized for failover? |
| Protocol and IP mode | Selects transport and IPv4/IPv6 behavior | What do endpoints and network paths support? |
| Authentication / AAA | Verifies user/device and can provide authorization/accounting | Which IdP, RADIUS servers, certificates and MFA apply? |
| Connect-time posture | Applies a configured posture profile where supported | Which device conditions are required? |
| Traffic steering | Determines which destinations traverse the VPN | Full or split tunnel? Which exceptions? |
| DNS and proxy steering | Controls name resolution and proxy behavior | Which resolvers and proxy paths are authoritative? |
| Client settings | Controls session and endpoint behavior | What timeouts, MTU and local-LAN behavior are appropriate? |

Cisco documents the console path as **Connect > End User Connectivity > Virtual Private Network**. Confirm current UI labels before following an operational runbook.

## 5. Tunnel protocols

Cisco Secure Access VPN profiles can offer TLS/DTLS and IKEv2. A profile can permit one or both, with a primary protocol selected when both are enabled.

- **TLS:** TLS-based VPN transport over a TCP connection.
- **DTLS:** Datagram transport for the TLS-based VPN experience, avoiding some TCP-over-TCP performance problems where supported.
- **IKEv2:** Internet Key Exchange version 2 establishes and manages IPsec security associations.

Do not claim one protocol is always faster or more secure. Validate endpoint support, egress restrictions, NAT/firewall behavior, packet loss, MTU/fragmentation and organizational requirements.

## 6. Authentication, authorization and accounting

- **Authentication:** Who or what is connecting?
- **Authorization:** What may that identity access?
- **Accounting:** What session/activity evidence is recorded?

| Method | Identity verification | Design considerations |
|---|---|---|
| SAML | User authenticates through an IdP | Align metadata, identity attributes, SSO and MFA |
| RADIUS | Configured RADIUS servers provide AAA | Validate reachability, shared secret, username format, MFA and authorization attributes |
| Certificate | Trusted client certificate is validated | Manage CA trust, identity fields, private key, expiry, renewal and revocation |
| Combined methods | Adds certificate validation to SAML/RADIUS in supported profiles | Decide which certificate represents user/device |

Cisco's VPN guidance discourages RADIUS username/password as the only factor when the RADIUS service does not provide MFA. Use a supported second factor, such as a certificate requirement, according to current guidance.

A successful assertion or certificate check is not enough if the returned username/UPN/email or certificate identity does not match the provisioned Secure Access identity. Verify group membership and authorization attributes as well as login success.

## 7. User tunnel versus machine tunnel

| User tunnel | Machine tunnel |
|---|---|
| Represents the person connecting | Represents the managed endpoint |
| Commonly uses SAML, RADIUS or a user certificate | Uses a machine certificate in the documented design |
| Supports user-specific access policy | Supports narrowly scoped unattended access |

Machine tunnels are useful when managed endpoints need pre-logon connectivity for domain services, endpoint management or software updates. Cisco's design guide states that a user-initiated VPN session replaces the machine tunnel; the machine tunnel can re-establish after the user VPN disconnects.

Do not grant a machine tunnel the same broad permissions as an employee. Permit only required infrastructure destinations and services. Verify that the machine certificate maps to a provisioned endpoint-device identity.

## 8. Full tunnel, split tunnel and DNS

- **Full tunnel:** Default traffic is directed through Secure Access, subject to configured DNS behavior and steering exceptions. This centralizes more traffic for inspection and policy, but increases dependency on the VPN path and available bandwidth.
- **Split tunnel:** Only selected destinations use the VPN; other traffic uses the endpoint's local interface. This can reduce VPN bandwidth, but creates more policy, visibility and data-protection considerations.

Do not assume split tunnel means all private traffic uses VPN and all public traffic bypasses it. The result depends on the profile's default mode, source/destination exceptions, DNS mode, proxy settings and client behavior.

Cisco's VPN profile documentation describes DNS modes including:
- **Default DNS:** uses the system-provided DNS behavior described by the profile.
- **Tunnel all DNS:** sends DNS traffic through the encrypted VPN.
- **Split DNS:** matching names use the local physical interface; non-matching names use the VPN.

DNS routing and application packet routing are related but distinct. A correct route with the wrong resolver can make a private application appear unavailable. Test name resolution separately and record which resolver answered.

## 9. Regions, IP pools and the return path

A VPN client pool is part of the routed architecture, not merely an administrative setting.

- Assign a pool to each profile region as required.
- Avoid overlap with customer LANs, cloud networks, other VPN pools and restricted ranges.
- Ensure the customer network has a route back to the assigned VPN client pool.
- Permit required traffic in both directions through firewalls.
- Size endpoint client pools for concurrent users, growth and regional failover.
- Consider geographically suitable alternate regions where resilience is required.
- Keep the endpoint client IP pool distinct from the **System IP Pool**. Cisco documents the System IP Pool as the source range for control-plane traffic such as RADIUS; allow it to reach required on-premises services (for example, RADIUS, DNS and certificate-status services) as applicable.

Cisco recommends configuring at least two nearby regions and planning enough endpoint pool capacity to accommodate failover. Its current guidance gives a practical baseline of roughly twice the normal per-region user capacity across the failover design (for example, 150 concurrent users per region means planning at least 300 addresses in the combined pool capacity). Treat this as Cisco's documented recommendation, not a universal sizing formula: validate the exact pool mapping, subnet limits, concurrent-session assumptions and regional behavior for the tenant. A regional transition can reset active sessions, so test failover rather than treating it as a checkbox.

### Why an NTG matters

For VPNaaS, the endpoint receives a VPN pool address and accesses routed destinations. The customer network must know how to return traffic to that pool. A typical design uses an NTG between Secure Access and the customer network.

1. Secure Access and the customer edge exchange or configure the required service and VPN-pool routes.
2. The customer router/firewall has a valid route to the VPN client pool.
3. Security policy permits only required source, destination and service combinations.
4. The private resource replies using the intended return route.
5. The response traverses the customer edge and NTG back to Secure Access and the endpoint.

Use static routes or BGP as supported by the chosen NTG design. Validate route advertisement, route preference, NAT, asymmetric routing and failover with the actual topology. A missing return route can produce a connected VPN with one-way traffic and application timeouts.

## 10. ABC Corp scenario

**Illustrative assumptions, not a real deployment:** ABC Corp has Delhi and Mumbai offices, remote employees, an HR portal, directory services and endpoint management. Some workflows need application-scoped access; others require routed VPN connectivity.

- Prefer client-based ZTA for supported employee-initiated HR portal access.
- Use VPNaaS for workflows requiring network-level or server-initiated connectivity.
- Deploy suitable NTG connectivity and customer-side return routes for VPN client pools.
- Use SAML with MFA for user VPN authentication; use machine certificates for narrowly scoped pre-logon management access where needed.
- Apply separate policies for user and machine identities.
- If regional resilience is required, use a primary and alternate region with non-overlapping, sufficiently sized pools.

| Identity | Destination | Required access | Design control |
|---|---|---|---|
| Employee user | HR portal | HTTPS | Prefer ZTA if supported |
| Employee user | Approved legacy network service | Specific ports | VPNaaS plus narrow network policy |
| Managed device before login | Domain / endpoint management | Required infrastructure ports only | Machine tunnel and device identity |
| Unmanaged personal device | Internal management subnet | None | Deny |

```mermaid
flowchart TD
 E[ABC Corp remote endpoint] --> Q{Access requirement?}
 Q -->|Supported user-initiated app| Z[Client-based ZTA]
 Z --> ZP[Application-specific policy] --> HR[HR portal]
 Q -->|Network-level / server-initiated| V[Cisco Secure Client VPN]
 V --> ID[User or machine authentication]
 ID --> ST[Posture and access policy]
 ST --> N[VPNaaS and NTG]
 N --> F[Customer routing and firewall]
 F --> M[Approved management or legacy service]
```

## 11. Design and validation checklist

### Before deployment
- [ ] Confirm the use case genuinely requires routed VPN connectivity.
- [ ] Compare VPNaaS with client-based and browser-based ZTA.
- [ ] Confirm subscription, feature availability, supported OS and client version.
- [ ] Define authentication, MFA, certificate lifecycle and identity mapping.
- [ ] Define posture requirements and least-privilege policy.
- [ ] Select regions and size non-overlapping client pools.
- [ ] Confirm NTG routing, route advertisement, NAT and return paths.
- [ ] Decide full/split tunnel, DNS and proxy behavior.
- [ ] Document expected failover and session-reset behavior.

### After deployment
- [ ] Confirm the correct VPN profile/XML is installed.
- [ ] Test authentication, MFA, certificate validation and identity mapping.
- [ ] Confirm the endpoint receives an address from the intended pool.
- [ ] Verify DNS for internal and external names.
- [ ] Test one explicitly permitted and one explicitly denied destination.
- [ ] Verify forward and return routing.
- [ ] Confirm firewall/policy logs show the expected identity and decision.
- [ ] Test machine-tunnel behavior before and after user sign-in, if used.
- [ ] Test regional failover and record user impact.
- [ ] Capture sanitized evidence and label it accurately as practiced or tenant-verified.

## Knowledge check

1. Why is a successful VPN tunnel not proof that an application is authorized?
2. What is the architectural difference between VPNaaS and client-based ZTA?
3. When is an NTG required in a VPNaaS design?
4. Why must the customer network have a return route to the VPN client pool?
5. Compare full-tunnel and split-tunnel trade-offs.
6. Why should DNS be tested independently from IP routing?
7. What is the difference between user and machine identity?
8. Why is RADIUS username/password alone discouraged when MFA is absent?
9. What must be considered when sizing regional IP pools for failover?
10. What evidence would you collect if the client connects but an internal application times out?

## Sources and currency

Product-specific statements are based on Cisco documentation reviewed on 19 December 2026. UI labels, feature entitlements, limits and platform requirements can change; re-check current documentation before implementation.

- [Cisco Secure Access — Manage Virtual Private Networks](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/vpns-and-proxies-intro/manage-virtual-private-networks.html) — VPN profiles, authentication, IP pools, traffic steering, DNS and client settings.
- [Cisco Secure Access — VPN on Cisco Secure Client](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/vpn-on-secure-client-intro/manage_virtual_private_networks_on_cisco_secure_client.html) — VPN XML profile deployment and CA trust.
- [Cisco Secure Access Design Guide](https://www.cisco.com/c/en/us/solutions/collateral/cisco-validated/security/csa-design-guide.html) — VPNaaS user/machine authentication, NTG routing and resilience.
- [Cisco Secure Access — Endpoint Data Center Selection](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/introduction-secure-access-intro/Endpoint_Data_Center_Selection.html) — regional selection behavior.
- [Cisco Secure Access — Quickstarts](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/get-started-secure-access-intro/quickstarts.html) — VPN onboarding overview.

**Evidence boundary:** This is a study lesson and conceptual design. It does not claim a lab was run or a live tenant was configured or verified.
