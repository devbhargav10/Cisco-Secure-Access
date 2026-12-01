# Engineering Checklists

## Discovery and onboarding
- [ ] Confirm business requirements, tenant/org ID, region and enabled capabilities.
- [ ] Inventory sites, CIDRs, overlaps, edge devices and public tunnel peers.
- [ ] Review routes, NAT, firewall policy and return paths.
- [ ] Document internal/external DNS requirements.
- [ ] Define traffic steering, bypass and exception requirements.
- [ ] Identify IdP, directory source, provisioning ownership and group lifecycle.
- [ ] Plan Resource Connector placement, reachability and resource assignment.
- [ ] Define test cases, evidence, rollback and change window.

## Private application access
- [ ] Confirm identity and group synchronization.
- [ ] Validate private resource hostname/IP and required ports.
- [ ] Confirm connector group assignment and connector health.
- [ ] Check connector DNS resolution, routes, firewall and target port.
- [ ] Test allowed and denied identities.
- [ ] Test application authentication and authorization separately.
- [ ] Capture timestamps, user, source, destination, policy and application result.

## Mover and leaver
- [ ] Remove obsolete group membership and assign the new role.
- [ ] Confirm provisioning synchronization.
- [ ] Verify old access is denied and expected new access works.
- [ ] Review active sessions, cached tokens and application-side entitlements.
- [ ] For leavers, disable/deprovision and verify revocation across layers.

## Internet security
- [ ] Confirm the traffic path and steering method.
- [ ] Validate DNS and TLS prerequisites.
- [ ] Test permitted and blocked destinations.
- [ ] Check inspection coverage and exclusions.
- [ ] Capture event evidence and user-visible behaviour.
- [ ] Document exceptions and rollback.

## DLP and file inspection
- [ ] Define data classes and approved test files.
- [ ] Confirm inspection path and supported file types/limits.
- [ ] Test monitor and enforce outcomes separately.
- [ ] Test encrypted, archived, nested and unsupported files where supported.
- [ ] Record false positives, false negatives and known blind spots.
- [ ] Never use real sensitive data in an unapproved test.
