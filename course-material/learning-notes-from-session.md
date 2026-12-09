# Consolidated Learning Notes

This is a compact index of the concepts covered in the learning programme. Detailed module notes belong in `phases/`.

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

## DLP
DLP detects or controls sensitive-data movement. Detection may use supported patterns, dictionaries, fingerprints or classifications. Begin in monitor mode where appropriate, tune false positives, test both allowed and blocked scenarios, then enforce under change control. Coverage depends on traffic path, identity, supported file types, encryption, file size and configured inspection capabilities. DLP is not malware sandboxing.

## Advanced security — current study position
Phase 7 Modules 1–5 are completed for study: DLP, file inspection/content analysis, cloud malware protection, Cisco Secure Malware Analytics and AI Guardrails. The file-inspection lesson covers extension versus actual format, magic bytes/signatures, parsing, archives/nested files, OCR, encryption boundaries, regex, proximity, indexing templates, identification and classification. Malware lessons distinguish hash reputation, inline/delayed verdicts, static analysis, sandbox detonation, IOCs and enforcement. AI Guardrails covers Security/Privacy/Safety, prompt/response direction, supported file criteria, HTTPS prerequisites, Monitor/Block, notifications and the streamed-response caveat documented by Cisco. Next study topic: Module 6 — Remote Browser Isolation. See the Phase 7 module notes for current Cisco sources and limits.
