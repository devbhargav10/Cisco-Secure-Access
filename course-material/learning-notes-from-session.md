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

## Advanced file inspection: next topic
Study file extension versus actual format, magic bytes/signatures, static inspection, archive and nested-file extraction, document parsing/OCR, encrypted/unsupported/malformed files, and how file inspection relates to malware analysis and DLP.
