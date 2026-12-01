# Engineering Checklists

## Onboarding
- [ ] Confirm tenant/org ID, package, region and requirements
- [ ] Inventory sites, CIDRs, overlaps, edge devices, public peers
- [ ] Review routes, NAT, firewall and return paths
- [ ] DNS/internal-name plan
- [ ] Document traffic steering and bypasses
- [ ] Identity, IdP, provisioning and group ownership
- [ ] Connector placement, reachability and resource definitions
- [ ] Validation, evidence, rollback and change window

## Private access
- [ ] User/group and synchronization verified
- [ ] Private resource and port correct
- [ ] Connector group assigned and healthy
- [ ] Connector DNS, route, firewall and target port checked
- [ ] HR allow and Finance deny tested
- [ ] App authentication/authorization tested separately
- [ ] Capture timestamp, identity, rule, event and app outcome

## Mover/leaver
- [ ] Remove old group/add new group
- [ ] Confirm provisioning sync
- [ ] Test old denial and new access
- [ ] Consider active sessions and app permissions
- [ ] Disable/deprovision leaver and address sessions

## Web inspection
- [ ] Traffic path confirmed
- [ ] DNS and TLS prerequisites checked
- [ ] Positive and negative test destinations
- [ ] Events captured
- [ ] Exceptions and rollback documented