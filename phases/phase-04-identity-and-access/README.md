# Phase 4 — Identity and Access

**Status: Learning completed** (learning record, not tenant deployment evidence).

## Module index

1. [Identity provisioning and sources](module-01-identity-provisioning-and-sources/README.md)
2. [Authentication and federation](module-02-authentication-federation/README.md)
3. [Authorization, groups and policies](module-03-authorization-groups-and-policies/README.md)
4. [Mover, leaver and access review](module-04-mover-leaver-access-review/README.md)

## Learning outcomes

- Distinguish directory/group sources, provisioning and federated authentication.
- Explain SAML/OIDC and MFA at the appropriate architectural layer.
- Evaluate group membership, policy scope, rule matching and authorization.
- Apply joiner/mover/leaver checks, including existing-session and application-side access.

For a mover, verify both the removal of previous access and the intended new access. A successful identity sync alone does not prove that old sessions or application entitlements have been revoked.
