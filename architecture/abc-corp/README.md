# ABC Corp | Illustrative Enterprise Case Study

ABC Corp is a fictional learning scenario used to test architecture and troubleshooting concepts. It is not a real customer environment and does not represent an implemented tenant.

## Scenario assumptions
- Approximately 300 employees.
- Delhi and Mumbai branch offices.
- Approximately 100 remote Windows users.
- Active Directory is the authoritative directory/group source in the learning model.
- Microsoft Entra ID is the configured federated identity provider; it may also be the SCIM provisioning source if that integration is configured.
- The illustrative hybrid path is AD directory synchronization to Entra ID, followed by Entra federation and (where configured) SCIM provisioning to Secure Access. Confirm the actual source-of-truth and provisioning chain in the tenant.
- HR Portal: `10.10.10.50:443`.
- HR group receives HR Portal access; Finance is denied by default.
- IT access is explicit and approved; contractor access is temporary and narrowly scoped.

## Access design
- Branch site connectivity is modelled using IPsec.
- Remote HR access is modelled using client-based, application-scoped ZTNA/private access.
- Resource Connector groups provide the private-resource path in the example.
- SWG applies only to eligible internet traffic that is actually steered to the service.
- Application-side authentication and authorization remain separate controls.

## Identity lifecycle example
When a user moves from HR to Finance:
1. Remove the old HR group membership.
2. Add the Finance group membership.
3. Confirm provisioning/group synchronization.
4. Test that HR Portal access is denied.
5. Test expected Finance access.
6. Review active sessions and application-side entitlements.

For a leaver, disable/deprovision the identity, address existing sessions according to the design, and verify access is revoked at both the access layer and application layer.

## Related documents
- [Architecture overview](architecture-overview.md)
- [Validation plan](validation-plan.md)
