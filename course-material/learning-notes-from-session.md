# Consolidated Cross-Phase Learning Notes

This file is a short index of recurring concepts across the course. It is not a second copy of the detailed phase lessons.

## Foundations and architecture

Secure Access is studied as a cloud-delivered security/access service for distributed users, devices, private applications and web traffic. SSE describes cloud-delivered security services; SASE combines networking and security capabilities. SWG secures eligible web traffic; ZTNA scopes private application access; CASB provides cloud application visibility and controls; DLP addresses sensitive-data movement.

## Network onboarding

Plan organization and region, sites and CIDRs, IPsec peers, routing, NAT, firewall rules, DNS, traffic steering, bypasses, return paths, validation and rollback. A tunnel being up is not proof that the intended application path works.

## Identity and access

AD may be the source of directory users and groups; Entra ID may act as the configured federated IdP. Authentication establishes identity, provisioning synchronizes identities/groups, and authorization decides access. For an HR-to-Finance mover, remove the old group, add the new group, verify sync, test both old and new access, and review active sessions and application-side entitlements.

## Internet security

SWG is an inspection/enforcement service; PAC/proxy or other steering mechanisms direct eligible traffic. DNS security and web inspection are distinct. TLS inspection depends on scope, trust, client compatibility and exclusions. Verify that traffic reaches the intended enforcement path before interpreting a policy result.

## Zero Trust and private access

Study application-scoped access, Resource Connectors and groups, private-resource definitions, DNS/routing/ports, client vs browser access, identity-aware rules and branch vs remote-user paths. Connector health, network reachability, policy authorization and application health are separate checks.

## Advanced security

Phase 7 is the canonical source for DLP, file inspection, cloud malware protection, Secure Malware Analytics, AI Guardrails, Remote Browser Isolation, endpoint security integration and advanced troubleshooting. Start at [Phase 7 — Advanced Security](../phases/phase-07-advanced-security/README.md); do not duplicate module explanations here.

## Cross-cutting troubleshooting principle

Prove the traffic or data path, confirm the feature and content are supported, verify prerequisites and effective identity/scope, distinguish detection from enforcement, and correlate events with endpoint and network evidence.
