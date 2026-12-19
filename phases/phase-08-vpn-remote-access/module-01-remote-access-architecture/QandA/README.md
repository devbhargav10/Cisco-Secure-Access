# Module 1 — Remote Access VPN Architecture Q&A

These answers reinforce the architecture lesson. Check current Cisco documentation for product-specific behavior.

## 1. What does a remote-access VPN provide?
An encrypted, routed connection from an individual endpoint over an untrusted network to resources reachable through the organization's VPN architecture. It does not automatically authorize every reachable network.

## 2. How is VPNaaS different from ZTA?
VPNaaS provides network-level routed connectivity. Client-based or browser-based ZTA grants application-scoped access to supported resources. Use VPN for workflows needing network protocols or server-initiated communication; prefer ZTA when access can be limited to a specific application.

## 3. Why use both VPNaaS and ZTA?
Applications have different requirements. A modern HR web app may fit ZTA, while a management workflow requiring network-level or server-initiated communication may need VPNaaS. Keep policies distinct and validate both paths.

## 4. What does a VPN profile define?
Connection settings such as regions/IP pools, protocol, authentication, posture, traffic steering, DNS/proxy behavior and client settings.

## 5. TLS/DTLS versus IKEv2?
TLS/DTLS are TLS-based VPN transport options using stream or datagram transport. IKEv2 establishes and manages IPsec security associations. Choice depends on supported client/platform behavior, network path and organizational requirements.

## 6. Why does a VPN client need an IP pool?
The pool assigns client addresses so routed traffic can be identified and returned to the remote endpoint. The customer network needs a valid return path to those addresses.

## 7. Why is an NTG important?
An NTG provides routed connectivity between Secure Access and customer networks for VPNaaS and other supported network use cases. It carries the path required to reach private resources and return traffic to VPN client pools.

## 8. SAML, RADIUS and certificate authentication?
SAML delegates user authentication to an IdP; RADIUS uses configured AAA infrastructure; certificate authentication validates a trusted client certificate and maps its fields to an identity. Supported combinations can add certificate validation to an IdP or RADIUS workflow.

## 9. Why is MFA important for RADIUS VPN authentication?
Password-only RADIUS can expose the connection to credential compromise. Cisco guidance discourages RADIUS username/password as the only factor when the RADIUS service does not provide MFA. Use a supported second-factor design.

## 10. What is a machine tunnel?
A VPN tunnel that authenticates a managed endpoint using a machine certificate for unattended connectivity. It can provide narrowly scoped access to domain or endpoint-management services before user sign-in.

## 11. What happens when a user tunnel starts while a machine tunnel is active?
Cisco's design guidance describes the user-initiated VPN connection replacing the machine tunnel. The machine tunnel can re-establish after the user VPN disconnects. Validate the deployed client/profile behavior.

## 12. Full tunnel versus split tunnel?
Full tunnel directs default traffic through Secure Access, subject to DNS behavior and exceptions. Split tunnel directs selected traffic through VPN while other traffic uses the local interface. Both need explicit DNS, proxy and exception design.

## 13. Does split DNS mean split tunneling?
No. Split DNS controls where DNS queries are resolved. Traffic steering controls where application packets travel. They interact but are not interchangeable.

## 14. Why can a connected VPN fail to reach an application?
Missing return routes, firewall drops, wrong routes, overlapping pools, DNS failure, incorrect policy, identity mismatch, posture failure, MTU/fragmentation or an unhealthy application.

## 15. What belongs in regional failover planning?
Alternate enabled regions, sufficient client IP capacity for the surviving region, compatible routing and policy, DNS/RADIUS reachability, application-site resilience and a tested failover procedure. Failover can reset active sessions.

## 16. How should access policy be tested?
Use a controlled test identity and synthetic endpoints. Test one explicitly permitted and one explicitly denied destination, capture client/authentication/policy/firewall evidence, and verify the actual identity and rule decision. Do not use production data or broad test permissions.
