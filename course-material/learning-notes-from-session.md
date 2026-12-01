# Learning Notes Consolidated from Supplied Course Export

This file consolidates the course material shared in this conversation. These are learning notes and proposed designs, not proof of tenant deployment.

## Course roadmap
1. Foundations 2. Architecture 3. Initial onboarding/network setup 4. Identity/access 5. Internet security 6. Zero Trust/private access 7. Advanced security 8. VPN/remote access 9. Monitoring/troubleshooting 10. Integrations/automation 11. Production engineering.

## Phase 1: Foundations
Secure Access is studied as cloud-delivered security/access for distributed users, devices, private apps and web traffic. SSE focuses on cloud security services; SASE combines networking and security. SWG protects web access; ZTNA scopes private application access; CASB provides cloud app visibility/controls; DLP controls sensitive-data movement; VPNaaS is network remote access. Secure Access is the service; Secure Client is endpoint software for supported connectivity.

## Phase 2: Architecture
Study tenant/org, organization ID, regions, network connections/tunnel groups, IPsec, Resource Connectors and groups, private resources, identity providers, user/group/device context, policies, dashboards/events. IPsec is network connectivity; Resource Connector provides connector-based access to assigned private resources. Connector health does not prove app health.

## Phase 3: Onboarding
Confirm org ID/package/region, sites/CIDRs and overlaps, public peers, firewall/NAT, routing/return path, DNS, steering scope, connection setup, policies, validation and rollback.

## Phase 4: Identity and access
AD may supply directory/group information; Entra may serve as federated IdP according to configured design. Authentication verifies identity, provisioning syncs data/groups, authorization decides access. Mover (HR to Finance): remove old group, add new, verify sync and both app access, consider sessions and application-side authorization. Leaver: disable/deprovision, handle sessions and verify app access.

## Phase 5: Internet security
SWG is inspection/enforcement; proxy/PAC is steering. Coverage requires supported traffic reaching the service. DNS controls and web inspection differ. TLS inspection requires compatible clients, trusted certificates, scope and exclusions. Topics: SWG, steering, DNS, TLS inspection, Internet Access Rules, threat protection, file inspection and monitoring.

## Phase 6: Zero Trust/private access
Study Zero Trust, app-scoped access vs VPN, Resource Connectors/groups, traffic path, client vs browser access, private rules, identity-based policies, branch vs remote, production design and runbooks. Remote HR access: client ZTA, identity/group policy, private resource and connector path, connector-to-app reachability, app authorization. Branches use site IPsec; VPNaaS is evaluated for broader remote-network access.

## Phase 7 Module 1: DLP
DLP protects sensitive data movement, not malware. Detection can use patterns, keywords/dictionaries, fingerprints and supported classifications. Monitor first, tune false positives, test positive/negative, then enforce. Inline and SaaS API DLP differ in coverage. Steering/API permissions, identity/activity, TLS visibility, file support, encryption, size and device context affect coverage. Upload and external sharing are distinct. Sandboxing is not DLP.

## Phase 7 Module 2 next
File identification, magic bytes, validation, static inspection, archive/nested extraction, parsing/OCR, encrypted/malformed/oversized/unsupported files and differences from DLP/malware analysis.

## ABC Corp learning scenario
Illustrative: about 300 staff, Delhi/Mumbai branches, 100 remote Windows users, AD+Entra, HR Portal 10.10.10.50:443. Proposed branch IPsec; remote HR via client ZTA/Resource Connector; HR group-scoped policy; SWG on configured steering. Not an actual deployment.

## Six troubleshooting questions
Who is connecting? Device/context? Destination? Traffic path? Policy? Evidence? Verify the traffic path before blaming policy or changing DNS/tunnels.