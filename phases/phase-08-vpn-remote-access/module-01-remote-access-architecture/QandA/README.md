# Module 1 — Remote Access VPN Architecture Q&A

These answers reinforce the architecture lesson. Product-specific behavior is linked to current Cisco documentation; verify the live tenant and release before implementation.

## 1. What does a remote-access VPN provide?
A protected, routed connection from an endpoint over an untrusted access network to destinations reachable through the VPN architecture. It protects traffic in transit; it does not automatically authorize every reachable destination.

## 2. What does a successful VPN connection prove?
It proves that the client established a VPN session. It does not prove that the user has access to a particular application, DNS resolved correctly, the forward route is correct, the customer network has a return route, or the application is healthy.

## 3. How is VPNaaS different from client-based ZTA?
VPNaaS provides routed network connectivity. Client-based ZTA provides application-scoped access to supported private applications. Prefer ZTA when the use case is one supported application; use VPNaaS when the workflow genuinely needs network-level connectivity.

## 4. How is browser-based ZTA different?
Browser-based ZTA provides browser-mediated access to supported private application types without enrolling the Secure Client ZTA module. It is not a general-purpose network tunnel and does not support every protocol or application.

## 5. What is the difference between an NTG and a Resource Connector Group?
An NTG provides routed network connectivity between Secure Access and customer networks for supported network-based use cases. A Resource Connector Group provides connector-based connectivity for supported ZTA application access. Do not treat a Resource Connector as a generic route for VPN client pools.

## 6. What does a VPN profile define?
It defines how a VPN connection is established and handled: FQDN/profile identity, regions and IP pools, IP version, protocols, authentication/AAA, connect-time posture, traffic steering, DNS/proxy behavior and Secure Client/session settings.

## 7. Which protocols can a Secure Access VPN profile use?
Cisco documents TLS/DTLS and IKEv2 as VPN profile protocol choices. A profile can enable one or both; when both are enabled, a primary protocol is selected. Confirm client/platform support and network reachability.

## 8. What is the difference between TLS and DTLS?
Both are TLS-based VPN transport options. TLS uses a reliable stream transport; DTLS uses datagram transport. DTLS can avoid some TCP-over-TCP performance problems, but it is not automatically faster on every network.

## 9. What does IKEv2 do?
IKEv2 negotiates and manages IPsec security associations. It is a different VPN transport approach from the TLS/DTLS option.

## 10. Why does a VPN client need an endpoint IP pool?
The endpoint pool supplies addresses assigned to remote VPN clients. Those addresses identify the VPN client subnet for routing, firewall policy and return traffic. Pools must not overlap customer, cloud, branch, home or other VPN address space.

## 11. What is the System IP Pool?
It is separate from the endpoint client IP pool. Cisco documents System IP Pool addresses as source addresses for Secure Access control-plane traffic such as RADIUS. Permit the required System IP ranges to reach on-premises RADIUS, DNS, CRL/OCSP and other required services.

## 12. Why is an NTG important for VPNaaS private access?
When VPN client traffic must reach a private customer network, the NTG provides the network connection path. The customer network must route the VPN client pool back through the intended firewall and NTG path.

## 13. Why can a VPN connect but an application time out?
Possible causes include incorrect traffic steering, DNS resolution, missing forward or return route, firewall drop, NAT/asymmetric routing, wrong access policy, identity mismatch, posture denial, MTU/fragmentation or application failure. Test each layer independently.

## 14. What is the difference between provisioning and authentication?
Provisioning makes users and groups available to Secure Access policies and reporting. Authentication verifies the person or device connecting. SCIM provisioning does not authenticate a VPN session; SAML authentication does not by itself create the Secure Access user/group inventory.

## 15. How does AD → Entra ID → Secure Access work?
AD users/groups are synchronized to Entra ID through Microsoft Entra Connect Sync or Cloud Sync. The Entra enterprise application **Cisco User Management for Secure Access** then provisions selected users/groups to Secure Access using SCIM. Entra can separately authenticate VPN users through SAML.

## 16. Why should the SAML identifier match the provisioned user?
Secure Access must associate the authenticated principal with the provisioned identity and its groups. If SCIM provisions the UPN but SAML returns a different email alias, authentication may succeed while identity-based policy matching fails.

## 17. Can Entra SCIM and the Cisco AD Connector provision the same users/groups simultaneously?
No. Cisco warns that concurrent synchronization of the same users and groups through both integrations is unsupported and can lead to inconsistent access-rule enforcement. Choose one provisioning source for each identity population and plan migrations carefully.

## 18. What is the difference between a user tunnel and a machine tunnel?
A user tunnel authenticates the person and supports user-specific policy. A machine tunnel authenticates a managed endpoint using a machine certificate for unattended connectivity, such as pre-logon domain or endpoint-management access. Machine-tunnel policy should be narrowly scoped.

## 19. What happens when a user tunnel starts while a machine tunnel is active?
Cisco's design guide states that the user-initiated VPN connection disconnects/replaces the machine tunnel; the machine tunnel can re-establish when the user VPN disconnects. Validate this with the deployed client and profile.

## 20. Why is RADIUS username/password alone discouraged?
Cisco strongly discourages password-only RADIUS VPN authentication. If the RADIUS service does not provide MFA, Cisco requires a second factor in Secure Access; a supported certificate requirement is one documented option.

## 21. Does split DNS mean split tunneling?
No. DNS mode controls where DNS queries are resolved. Traffic steering controls which application packets use the VPN. They interact but are not interchangeable.

## 22. How should regional IP pools be sized?
Size each surviving region for its normal concurrent users plus users expected to fail over from another region. Cisco's current example also accounts for a vEDC failure in the surviving region. Use the current documented assumptions and actual tenant pool mapping; do not apply a simplistic multiplier without checking the failure model.

## 23. What should be tested after provisioning or group changes?
Verify the source directory, Entra sync, Entra provisioning logs, Secure Access user/group inventory, authenticated identifier, effective group membership, and both an allowed and denied access case. Account for asynchronous provisioning intervals.

## 24. What belongs in the evidence record?
Capture timestamp/timezone, test user/device, client version/profile, selected region/protocol, authentication result, assigned client IP, DNS resolver/response, route/5-tuple, NTG state, firewall decision, application result and relevant event IDs. Sanitize secrets and customer data.

## Official references
- [Cisco Secure Access — Manage Virtual Private Networks](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/vpns-and-proxies-intro/manage-virtual-private-networks.html)
- [Cisco Secure Access Design Guide](https://www.cisco.com/c/en/us/solutions/collateral/cisco-validated/security/csa-design-guide.html)
- [Provision Users and Groups from Microsoft Entra ID](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/identity-providers-intro/provision_users_and_groups_from_microsoft_entra_id.html)

**Evidence boundary:** These are study answers, not evidence of a completed lab or tenant configuration.
