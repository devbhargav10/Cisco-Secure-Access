# Module 1 — Remote Access VPN Architecture

**Status: Completed study — learner confirmed completion on 10 December 2026.** This records study completion only. It is not evidence of a lab run, production deployment, or live-tenant verification.

## Learning objectives

By the end of this module, you should be able to:

- Explain the security purpose and limits of remote-access VPN.
- Trace a Cisco Secure Access VPN-as-a-Service (VPNaaS) session from endpoint authentication through private-resource routing and return traffic.
- Select between VPNaaS, client-based Zero Trust Access (ZTA), browser-based ZTA, and site-to-site connectivity.
- Explain VPN profiles, regions, endpoint IP pools, System IP Pools, authentication, posture, traffic steering, DNS, and Network Tunnel Groups (NTGs).
- Distinguish directory provisioning, user authentication, device identity, authorization, and accounting.
- Explain user tunnels and machine tunnels and design least-privilege access for each.
- Size regional address capacity using Cisco's documented failover model rather than an assumed universal multiplier.
- Troubleshoot a tunnel that connects but cannot resolve or reach an application.

## 1. What remote-access VPN provides

A remote-access VPN gives an individual endpoint a protected, routed connection over an untrusted access network such as home broadband or public Wi-Fi. The tunnel protects traffic in transit between the endpoint and the VPN service. It does **not** automatically authorize every destination reachable through that routed connection.

Cisco Secure Access VPN-as-a-Service (VPNaaS) provides cloud-hosted remote-access VPN through Cisco Secure Client. It is appropriate when a workflow needs network-level connectivity, such as access to multiple internal services, non-browser protocols, or supported server-initiated/peer-to-peer communication patterns that are not naturally represented as one application-scoped ZTA connection.

Treat these as separate decisions:

1. **Connection:** Can the endpoint establish a VPN session?
2. **Identity:** Which user or managed device authenticated?
3. **Authorization:** Which destinations and services may that identity reach?
4. **Forwarding:** Does the packet follow the intended tunnel, NTG, firewall, and route?
5. **Application:** Is the destination service healthy and listening?

A green VPN status answers only the first question.

## 2. Choose the right access pattern

| Pattern | Connectivity model | Typical fit | Important boundary |
|---|---|---|---|
| VPNaaS | Routed remote-access VPN from endpoint to Secure Access | Network-level access and workflows needing routed connectivity | Apply narrow access rules; a tunnel is not blanket authorization |
| Client-based ZTA | Application-scoped access using the Secure Client ZTA module | User-initiated access to supported private applications | Does not provide general network access |
| Browser-based ZTA | Browser-mediated access to supported private applications | Supported web, SSH, and RDP use cases without enrolling the ZTA client module | Limited to supported application types and workflows |
| Site-to-site network tunnel / NTG | Routed connectivity between customer networks and Secure Access | Branches, data centers, VPNaaS resource reachability, and supported network-based designs | Requires tunnel, route, firewall, and return-path design |
| Resource Connector Group | Connector-initiated connectivity to private applications | Client-based or browser-based ZTA application paths | Not a substitute for an NTG when the design requires general routed connectivity to a VPN client pool |

**Decision rule:** Prefer ZTA when access can be expressed as a specific supported application. Use VPNaaS when the use case genuinely needs routed network connectivity. Use an NTG for the relevant network route between Secure Access and the customer network; use Resource Connector Groups for their supported application-scoped ZTA paths. Do not assume that deploying a Resource Connector alone creates a route back to a VPN client pool.

## 3. Reference architecture and packet flow

The diagram is a logical design, not a claim about physical service placement. The exact regional service, protocol, authentication and routing behavior depend on the VPN profile and tenant.

```mermaid
flowchart LR
  subgraph Remote["Untrusted remote network"]
    U[Managed endpoint]
    SC[Cisco Secure Client VPN module]
    U --> SC
  end

  subgraph Cloud["Cisco Secure Access"]
    VPN[VPNaaS regional service]
    AUTH[User or machine authentication]
    CTX[Identity and connect-time posture]
    POLICY[Applicable access policy]
    POOL[Endpoint VPN client IP pool]
    VPN --> AUTH --> CTX --> POLICY
    VPN --- POOL
  end

  subgraph Enterprise["Customer network"]
    NTG[Network Tunnel Group]
    FW[Customer firewall / router]
    APP[Approved private services]
    NTG --> FW --> APP
  end

  SC -->|Configured TLS/DTLS or IKEv2| VPN
  POLICY -->|Permitted routed traffic| NTG
  APP -->|Return traffic to VPN client pool| FW
  FW --> NTG --> VPN --> SC
```

### Session stages

1. **Client readiness:** Install a supported Cisco Secure Client release with the VPN module. Deploy the intended VPN profile/XML and any required trust certificates.
2. **Endpoint discovery:** The client uses the configured VPN FQDN/profile and regional selection behavior.
3. **Tunnel negotiation:** The client establishes one of the protocols enabled in the profile: TLS/DTLS or IKEv2.
4. **Address assignment:** Secure Access assigns an endpoint address from an IP pool associated with the VPN profile and selected region.
5. **Authentication:** The configured SAML, RADIUS, certificate, or supported combined method authenticates the user and/or device.
6. **Context and policy:** The service evaluates the identity, applicable connect-time posture and access-policy conditions.
7. **Traffic handling:** Profile steering, DNS and proxy settings determine which traffic uses the VPN and how names are resolved.
8. **Forwarding:** Permitted traffic traverses the intended Secure Access-to-customer network path, commonly through an NTG for routed private-network access.
9. **Return path:** The customer network must route response traffic back to the VPN client pool through the intended firewall and NTG path.
10. **Evidence:** Correlate client state, authentication, assigned address, DNS, route, policy, firewall and application logs.

A successful authentication does not prove authorization. A successful tunnel does not prove forward routing, return routing, DNS correctness, or application health.

## 4. Identity architecture: AD, Entra ID, and Secure Access

Directory provisioning and VPN authentication are separate functions. Provisioning makes users and groups available to Secure Access policies and reporting. Authentication verifies a user when a connection requires sign-in. SAML does not, by itself, import users or groups.

For an organization whose authoritative user directory is on-premises Active Directory, a common cloud-first design is:

```mermaid
flowchart TB
  AD[On-premises Active Directory<br/>Users and security groups]
  SYNC[Microsoft Entra Connect Sync<br/>or Cloud Sync]
  ENTRA[Microsoft Entra ID<br/>Cloud directory]
  SCIM[Cisco User Management for Secure Access<br/>SCIM 2.0 provisioning]
  SA[Secure Access directory<br/>Users and groups for policy]
  SAML[Entra ID SAML authentication]
  VPN[VPNaaS user authentication]
  POLICY[Identity-based VPN / access policy]

  AD -->|Directory synchronization| SYNC --> ENTRA
  ENTRA -->|SCIM users and groups| SCIM --> SA
  ENTRA -->|SAML assertion at sign-in| SAML --> VPN
  SA --> POLICY
  VPN --> POLICY
```

The responsibilities are:

- **AD DS:** authoritative on-premises user and group source, if that is how the organization manages identities.
- **Entra Connect Sync or Cloud Sync:** synchronizes the selected AD identities to Entra ID. This is a Microsoft directory-hybrid function, not a Cisco Secure Access connector.
- **Entra ID SCIM provisioning:** provisions selected users and groups into the Secure Access directory through the Cisco User Management for Secure Access enterprise application.
- **Entra SAML:** authenticates the user during VPN sign-in and applies the configured Entra authentication controls, including MFA.
- **Secure Access policy:** evaluates the provisioned identity/group and the configured connection context.

### Entra SCIM prerequisites and important limits

For Entra-only cloud-to-cloud provisioning of users and groups, Cisco states that an on-premises Cisco AD Connector is not required. Microsoft Entra Connect Sync / Cloud Sync is still used upstream when AD DS is the source directory; it is not the Cisco AD Connector.

For the documented Entra provisioning integration, prepare:

- A Secure Access Full Admin account to create the cloud identity-provider integration.
- A Microsoft Entra tenant with the required premium Entra licensing for provisioning.
- The Secure Access API Identity URL and a generated SCIM token.
- The **Cisco User Management for Secure Access** enterprise application in Entra ID.
- A defined assignment scope for users and groups. Cisco recommends assigning a dynamic **All Users** group to help ensure all intended users are provisioned; assign additional groups as needed for policy use.
- Attribute mappings that preserve a stable identity key.

Cisco's documented user mapping includes `userName` ← `userPrincipalName`, `externalId` ← `objectId`, `displayName`, given name, surname, and active state. Group mapping includes display name, object ID, and members. Review the mappings in the current Entra application rather than assuming that a customized mapping is equivalent.

Operational limits and cautions documented by Cisco include:

- A maximum of 1,000 Entra groups can be provisioned; the user count is not subject to that same group limit.
- After initial provisioning, Entra changes are normally synchronized on an approximately 40-minute cycle; updates can take up to an hour. Large initial imports can take several hours.
- Entra group assignment to SaaS applications does not support nested group membership in the documented provisioning flow.
- Guest users can be provisioned into the same Secure Access user group as other Entra-provisioned users. Review guest access carefully before assigning broad access rules.
- Refresh the SCIM token at least every 90 days and update the Entra enterprise application immediately after generating the replacement.
- Do not concurrently provision the same users and groups through both Entra SCIM and the Cisco AD Connector. Cisco warns this can produce inconsistent access-rule enforcement.

If the design requires direct AD-derived IP-to-user mapping or AD-based device identity for machine tunnels, evaluate the Cisco AD Connector and the applicable virtual-appliance design separately. Do not enable overlapping user/group provisioning from both sources. For AD-provisioned machine-tunnel device identities, the current Cisco design guide specifies AD Connector 1.14.4 or later and requires the device authentication property to match the identifier in the machine certificate. An alternative supported device-record workflow is the Identities Registration API.

### Identity matching is a design requirement

Choose the identity key before configuring SCIM, SAML claims, RADIUS username format, or certificate fields. For example, if Secure Access provisions `alex@corp.example.com` as the user's UPN and the VPN SAML assertion returns `alex@example.com`, do not assume the values will match merely because both belong to Alex. Align the authentication identifier with the provisioned identity and test with representative users.

**Remember the four separate identity concepts:**

| Concept | Question answered | Example |
|---|---|---|
| Provisioning | Does Secure Access know the user/group? | Entra SCIM creates the user and HR group |
| Authentication | Who is signing in? | Entra SAML validates the employee |
| Device identity / posture | Which managed endpoint is connecting and what is its state? | Machine certificate and supported posture result |
| Authorization | What may this identity/device access? | HR group may access HR application over HTTPS |

## 5. VPN profile building blocks

| Component | Purpose | Design questions |
|---|---|---|
| Profile identity and FQDN | Names the profile and connection endpoint | Which user/device population and DNS name use it? |
| Regions and endpoint IP pools | Select regional service locations and assign client addresses | Are pools unique, non-overlapping and sized for failure scenarios? |
| System IP Pool | Source addresses for Secure Access control-plane connectivity such as RADIUS | Can these source ranges reach required on-premises RADIUS, DNS and certificate-status services? |
| IP version | Enables IPv4 and/or IPv6 behavior | Are endpoint, pool, routes, firewall and applications consistent? |
| Tunnel protocol | TLS/DTLS and/or IKEv2 | Which transport is supported and reachable on the endpoint network? |
| Authentication / AAA | Verifies user/device and can provide authorization/accounting | Which IdP, RADIUS servers, certificates and MFA are used? |
| Connect-time posture | Applies a configured posture profile where supported | Which device conditions are required and what happens when posture is missing? |
| Traffic steering | Determines which destinations traverse the VPN | Full or split tunnel? Which explicit exceptions? |
| DNS and proxy steering | Controls name resolution and proxy behavior | Which resolver answers internal names? Does DNS follow the intended path? |
| Client/session settings | Controls session and endpoint behavior | What timeout, MTU, local-LAN and client-management settings are appropriate? |

The current Cisco help documents the VPN profile workflow under **Connect > End User Connectivity > Virtual Private Network**. Treat console navigation as version-sensitive and confirm the live UI before using this as a change runbook.

## 6. Tunnel protocols: TLS/DTLS and IKEv2

The VPN profile can enable TLS/DTLS, IKEv2, or both. If both are enabled, the profile requires a primary protocol selection.

- **TLS/DTLS:** TLS-based VPN transport. TLS uses a reliable stream transport; DTLS provides datagram transport for supported VPN operation. DTLS can avoid some TCP-over-TCP performance issues, but actual performance depends on network quality, client behavior and the path.
- **IKEv2:** Internet Key Exchange version 2 negotiates and manages IPsec security associations used by the VPN.

Do not claim one protocol is universally faster or more secure. Validate supported client/platform versions, outbound firewall policy, NAT behavior, UDP reachability for the selected datagram path, packet loss, MTU/fragmentation and organizational requirements. Change one variable at a time during troubleshooting.

## 7. Authentication, authorization and accounting

- **Authentication:** Who or what is connecting?
- **Authorization:** What may that authenticated identity/device access?
- **Accounting:** What session activity is recorded for operations and audit?

| Method | Identity verification | Engineering considerations |
|---|---|---|
| SAML | User authenticates through an identity provider | Match the returned username to the provisioned identity; align metadata, signing certificates, MFA and re-authentication |
| RADIUS | Configured RADIUS servers provide AAA | Validate source reachability from each region, shared secret, username format, MFA, authorization attributes and accounting |
| Certificate | Trusted client certificate is validated | Manage CA trust, certificate identity fields, private key, EKU/purpose, expiry, renewal and revocation |
| SAML/RADIUS + certificate | Combines the selected user authentication service with certificate validation | Decide whether user, machine or multiple certificates are required and which identifier drives policy matching |

Cisco strongly discourages RADIUS username/password as the only authentication factor. If the RADIUS service does not provide MFA, Cisco requires a second factor in Secure Access for VPN authentication; a supported certificate requirement is one documented option.

RADIUS can perform authentication, authorization and accounting as distinct functions. For example, SAML can authenticate a user while ISE performs RADIUS authorization/accounting. In that arrangement, the RADIUS authorization request carries the authenticated username; it is not necessarily repeating password authentication. Configure the ISE policy and Secure Access profile for the intended workflow.

For regional RADIUS designs, allow the Secure Access **System IP Pool** source ranges to reach the configured RADIUS services and validate connectivity from every deployed region. Do not confuse the System IP Pool with the endpoint VPN client IP pool.

## 8. User tunnel versus machine tunnel

| User tunnel | Machine tunnel |
|---|---|
| Represents the person signing in | Represents a managed endpoint |
| Uses the configured user authentication method, such as SAML, RADIUS or a user certificate | Uses a machine certificate for unattended connectivity |
| Applies user/group access policy | Should receive only narrowly scoped device permissions |
| Normally starts with user sign-in | Can provide connectivity before user sign-in |

Use a machine tunnel when managed endpoints require unattended connectivity for domain communication, endpoint management or software updates. Cisco's design guidance states that a user-initiated VPN session disconnects/replaces the machine tunnel; the machine tunnel can re-establish after the user VPN disconnects. Validate the behavior with the deployed Secure Client version and profile.

Provision an endpoint-device identity through the supported AD Connector or Identities Registration API workflow. The certificate identifier must match the provisioned endpoint-device record. For AD-provisioned machine-tunnel identities, Cisco's current design guide specifies AD Connector version 1.14.4 or later and matching the device authentication property to the certificate field (for example, DNS host name or common name).

Do not create a machine tunnel with the same broad access as a logged-in employee. Permit only the infrastructure services needed before user authentication, then apply user-specific authorization after the user tunnel is established.

## 9. Full tunnel, split tunnel, DNS and proxy behavior

- **Full tunnel:** The profile directs the configured default traffic through Secure Access, subject to the profile's steering and proxy settings. This can centralize inspection and policy, but increases dependency on VPN availability, capacity and the remote path.
- **Split tunnel:** Only traffic selected by the profile's steering rules traverses the VPN; other traffic uses the endpoint's local interface. This can reduce VPN bandwidth but introduces explicit bypass, visibility and data-protection considerations.

Do not assume split tunnel means "all private traffic through VPN and all public traffic direct." Actual behavior depends on the profile's default mode, include/exclude rules, DNS mode, proxy settings, local-LAN settings and client platform.

Cisco documents these VPN DNS modes:

- **Default DNS:** uses the system-provided DNS behavior described by the profile and its regional/custom DNS configuration.
- **Tunnel all DNS:** routes DNS traffic over the encrypted VPN connection.
- **Split DNS:** names that match the configured route-DNS criteria use the local physical interface; non-matching names are handled through the VPN.

DNS resolution and application packet routing are related but distinct. A hostname can resolve to the wrong address even when the packet route is otherwise correct. Conversely, a name can resolve correctly while the application route or return path is broken. Test DNS separately and record the queried FQDN, resolver, interface/path, response and returned address.

Proxy override settings used after the VPN tunnel is active are distinct from the Secure Client proxy settings that govern the VPN connection itself. Treat proxy steering as a separate layer during design and troubleshooting.

## 10. Regions, IP pools, System IP Pools and return routing

A VPN client pool is a routed address range, not merely a console setting.

### Endpoint client IP pool

- Define non-overlapping address space that does not conflict with customer LANs, cloud VPC/VNets, branch networks, local home networks or other VPN pools.
- Assign the required IP pool to each region in the VPN profile. Cisco's current help states that a VPN profile must have at least one IP pool assigned in each configured region.
- Plan IPv4/IPv6 consistently. If IPv6 is enabled, validate end-to-end support, address counts, DNS, routing and firewall policy.
- Size each surviving region for normal concurrent sessions plus the sessions expected to fail over from another unavailable location.
- Confirm the customer network has a route back to each client pool and that stateful firewalls/NAT do not create asymmetric paths.

### System IP Pool

The System IP Pool is different from the endpoint client pool. Cisco documents it as the source range for Secure Access control-plane traffic such as RADIUS. Permit the required System IP Pool ranges to reach on-premises RADIUS, DNS, CRL/OCSP and other required services. Size and configure it using the current Cisco requirements; do not advertise it as the VPN endpoint client subnet.

### Regional failover sizing

Cisco recommends at least two geographically close regions to support regional resilience. Its current VPN help gives a concrete example:

- A region normally supporting 100 users needs 100 available endpoint addresses for its normal load.
- If another 100-user region fails, the surviving region must support 200 active users and therefore needs 200 addresses for that combined load.
- Cisco's example further states that the surviving region should have 400 available addresses to retain that 200-user capacity if one virtual edge data center (vEDC) in that region becomes unavailable.

Cisco also gives a simplified example of 150 users per region and a combined pool of at least 300 addresses for the regional failover case. Do not reduce this to a universal "always double the pool" rule: apply the detailed vEDC and region assumptions to the actual design, check the current UI's pool mapping, and test the failover behavior. Cisco notes that regional transitions can reset sessions before users are transferred to the surviving location.

### Why an NTG matters

For VPNaaS traffic destined for private networks, the customer network needs a routed path to and from the VPN client pool. A common design uses a Network Tunnel Group between Secure Access and the customer network.

1. Define the required network connections and associate them with the intended NTG.
2. Exchange or configure the customer-side routes for the relevant private prefixes and VPN client pool ranges, using static routing or BGP where supported by the design.
3. Permit only the required source, destination and service combinations in firewalls.
4. Ensure the private resource's response follows the intended route back to the VPN client pool.
5. Validate route preference, NAT, asymmetric routing and failover behavior.

A missing return route can produce a VPN that is fully connected but application traffic that times out or works in only one direction.

## 11. ABC Corp worked example

**Illustrative assumptions, not a real deployment:** ABC Corp has 300 employees across Delhi and Mumbai and 100 remote Windows users. AD and Entra ID provide workforce identity. The private HR portal is `10.10.10.50:443`, and access is restricted to the HR group. Branch connectivity uses site-to-site IPsec.

### Access selection

- Prefer client-based ZTA for supported employee-initiated access to the HR portal, because the requirement is application-scoped HTTPS access.
- Use VPNaaS for approved workflows that need routed network access or server-initiated communication.
- Use an NTG and customer-side routing/firewall policy for private network reachability from VPN client pools.
- Use Entra ID SAML with the organization's MFA policy for user VPN authentication, after matching the SAML identifier to the provisioned Secure Access user.
- If pre-logon management connectivity is required, evaluate a separate machine tunnel with a machine certificate, endpoint-device identity and narrowly scoped access rules.
- Plan primary and alternate regions, client pools, DNS/RADIUS reachability and route behavior using Cisco's current sizing guidance.

| Identity | Destination | Required access | Design control |
|---|---|---|---|
| Employee in HR group | HR portal `10.10.10.50:443` | HTTPS only | Prefer ZTA if supported; HR group authorization |
| Employee outside HR | HR portal | None | Deny through identity-based policy |
| Employee user | Approved legacy network service | Specific ports only | VPNaaS with narrow network policy |
| Managed endpoint before sign-in | Domain / endpoint management services | Required infrastructure ports only | Machine tunnel and endpoint-device identity |
| Unmanaged personal device | Internal management subnet | None | Deny |

### Example user identity path

```mermaid
sequenceDiagram
  participant AD as On-prem AD
  participant Entra as Entra ID
  participant SCIM as Secure Access SCIM
  participant User as Remote employee
  participant VPN as Secure Access VPNaaS
  participant App as Private application

  AD->>Entra: Sync user and HR group
  Entra->>SCIM: Provision user and group
  SCIM->>VPN: User/group available for policy
  User->>VPN: Start VPN session
  VPN->>Entra: SAML authentication request
  Entra-->>VPN: Signed assertion with matching identifier
  VPN->>VPN: Evaluate identity, posture and policy
  VPN->>App: Permit only authorized routed traffic
  App-->>VPN: Return traffic via NTG and client-pool route
```

## 12. Design and validation checklist

### Before deployment

- [ ] Confirm the use case genuinely requires routed VPN connectivity.
- [ ] Compare VPNaaS with client-based and browser-based ZTA.
- [ ] Confirm subscription, feature entitlement, supported operating systems and Secure Client version.
- [ ] Decide the authoritative directory and one provisioning source for each user/group population.
- [ ] If using AD → Entra → Secure Access, validate AD-to-Entra sync before configuring SCIM.
- [ ] Configure SCIM provisioning and verify user/group assignment, mapping and lifecycle behavior.
- [ ] Configure SAML separately and match its returned identifier to the provisioned identity.
- [ ] Define user and machine authentication, MFA, certificate lifecycle and device identity.
- [ ] Define posture requirements and the behavior when posture is unavailable or stale.
- [ ] Select regions and size endpoint client pools for normal load and documented failover assumptions.
- [ ] Configure System IP Pool reachability for RADIUS/DNS/PKI services as required.
- [ ] Confirm NTG connectivity, route advertisement, NAT, firewall rules and return paths.
- [ ] Decide full/split tunnel, DNS, proxy and local-LAN behavior.
- [ ] Document expected failover and session-reset behavior.

### After deployment

- [ ] Confirm the correct Secure Client VPN module and VPN XML profile are installed.
- [ ] Test user authentication, MFA, certificate validation and identity matching.
- [ ] Confirm the endpoint receives an address from the intended region/pool.
- [ ] Verify DNS for internal and external names and record the answering resolver.
- [ ] Test one explicitly permitted and one explicitly denied destination.
- [ ] Verify forward and return routing through the intended NTG.
- [ ] Confirm firewall and policy logs show the expected identity and decision.
- [ ] Test machine-tunnel behavior before and after user sign-in, if used.
- [ ] Test regional failover, pool capacity and session-reset impact.
- [ ] Capture sanitized evidence and label it accurately as practiced or tenant-verified.

## 13. Knowledge check

Answer these without looking at the lesson, then explain the reasoning:

1. Why is a successful VPN tunnel not proof that an application is authorized or reachable?
2. What is the architectural difference between VPNaaS and client-based ZTA?
3. When does an NTG provide a different function from a Resource Connector Group?
4. Why must the customer network have a return route to the VPN client pool?
5. Distinguish endpoint client IP pools from System IP Pools.
6. What is the difference between provisioning users/groups through Entra SCIM and authenticating a user through Entra SAML?
7. Why must the SAML identifier match the provisioned Secure Access identity?
8. Why is RADIUS username/password alone discouraged when the RADIUS service does not provide MFA?
9. What distinguishes a user tunnel from a machine tunnel, and why must machine-tunnel permissions be narrow?
10. Compare full-tunnel and split-tunnel trade-offs.
11. Why should DNS be tested independently from IP routing?
12. How should regional VPN client pools be sized for regional and vEDC failover?
13. What evidence would you collect if the client connects but an internal application times out?
14. How would you prevent duplicate or inconsistent user/group provisioning when both AD and Entra are present?

## Sources and currency

Product-specific statements were checked against Cisco documentation available on **31 December 2026**. UI labels, entitlements, supported platforms, limits and service behavior can change; re-check the live documentation and tenant before implementation.

- [Cisco Secure Access — Manage Virtual Private Networks](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/vpns-and-proxies-intro/manage-virtual-private-networks.html) — regions, endpoint/System IP pools, regional failover, VPN profiles, protocols, authentication, DNS, proxy and client settings. Updated 17 December 2026.
- [Cisco Secure Access Design Guide](https://www.cisco.com/c/en/us/solutions/collateral/cisco-validated/security/csa-design-guide.html) — directory provisioning and identity matching, VPNaaS user/machine authentication, NTG design and deployment validation. Updated 4 December 2026.
- [Cisco Secure Access — Provision Users and Groups from Microsoft Entra ID](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/identity-providers-intro/provision_users_and_groups_from_microsoft_entra_id.html) — SCIM prerequisites, limits, attributes, cadence and token management.
- [Cisco Secure Access — Provision Users, Groups, and Endpoint Devices from Active Directory](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/provisioning-active-dir-intro/provision_users_groups_and_endpoint_devices_from_active_directory.html) — AD Connector provisioning.
- [Microsoft Entra Connect Sync documentation](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/whatis-azure-ad-connect) — synchronizing on-premises AD identities to Entra ID.

**Evidence boundary:** This is a learning reference and proposed design. It does not claim that the ABC Corp topology, SCIM integration, VPN profile, NTG, or any production tenant has been configured or verified.
