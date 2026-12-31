# Active Directory → Microsoft Entra ID → Cisco Secure Access

**Purpose:** Reference architecture and implementation checklist for synchronizing workforce users and groups from on-premises Active Directory (AD DS) to Microsoft Entra ID and provisioning those identities into Cisco Secure Access.

**Scope:** This document covers identity synchronization and provisioning. It distinguishes those functions from user authentication, device identity, and resource authorization. It is a design guide, not evidence of a configured tenant.

## 1. Recommended architecture

For an organization whose authoritative workforce directory is on-premises AD, use the following cloud-first flow when the required features and licensing are available:

```mermaid
flowchart TB
  subgraph OnPrem["Customer / on-premises identity"]
    AD[Active Directory Domain Services<br/>Users, attributes, security groups]
    SYNC[Microsoft Entra Connect Sync<br/>or Microsoft Entra Cloud Sync]
    AD -->|Selected users and groups| SYNC
  end

  subgraph CloudIdentity["Microsoft cloud identity"]
    ENTRA[Microsoft Entra ID<br/>Synchronized users and groups]
    APP[Cisco User Management for Secure Access<br/>Enterprise application]
    ENTRA -->|SCIM 2.0 provisioning| APP
  end

  subgraph CiscoCloud["Cisco cloud"]
    SA[Secure Access directory<br/>Provisioned users and groups]
    POL[Identity-based access rules]
    APP -->|Create / update / deactivate| SA
    SA --> POL
  end

  ENTRA -->|SAML 2.0 sign-in| SSO[Secure Access VPN / SSO authentication]
  SSO --> POL
```

### What each component does

| Component | Responsibility | What it does not do |
|---|---|---|
| AD DS | Maintains on-premises users, groups and directory attributes | Does not directly provision Entra SCIM objects by itself |
| Entra Connect Sync / Cloud Sync | Synchronizes selected directory objects from AD to Entra ID | Is not the Cisco AD Connector |
| Entra ID | Cloud directory and optional SAML identity provider | SAML sign-in alone does not populate Secure Access users/groups |
| Cisco User Management for Secure Access | Uses SCIM to provision users and groups from Entra ID | Does not authenticate the VPN tunnel merely by provisioning |
| Cisco Secure Access | Stores provisioned identities for policy and reporting | Does not infer authorization simply because a user exists |

For Entra-only cloud-to-cloud user/group provisioning, Cisco states that an on-premises Cisco AD Connector is not required. The Microsoft Entra Connect Sync / Cloud Sync component remains responsible for synchronizing the on-premises directory into Entra ID; it is not a Cisco AD Connector.

**Key distinction:** AD → Entra synchronization is a Microsoft hybrid-identity operation. Entra → Secure Access provisioning is a separate SCIM integration. Entra SAML authentication is a third, separate flow.

## 2. Prerequisites

### On-premises AD

- Working AD DS domain and healthy domain controllers.
- DNS and time synchronization functioning correctly.
- Correct user attributes, including a verified UPN suffix suitable for cloud sign-in.
- Security groups designed for access policy (for example, HR, Finance and IT).
- OU / filtering scope agreed with the identity team.
- A test user and test group that do not grant broad production access.

### Microsoft Entra ID

- An active Entra tenant and administrative access.
- Microsoft Entra Connect Sync or Cloud Sync configured and healthy.
- The required Entra premium license for the documented Secure Access provisioning integration.
- Correct source anchor / matching behavior and attribute synchronization.
- A decision about guest users and which users/groups are in provisioning scope.

### Cisco Secure Access

- Full Admin role for directory integration.
- The correct organization/tenant selected.
- The **Identity Provider** provisioning option configured for Entra ID.
- A generated Secure Access SCIM token and API Identity URL.
- A change owner and secure process for rotating the SCIM token.

## 3. Configure AD → Entra synchronization

1. Confirm AD DS health, DNS, time, UPN suffixes and directory attributes.
2. Install and configure Microsoft Entra Connect Sync or Cloud Sync using Microsoft's current guidance.
3. Select the intended AD forest, OUs and objects; do not synchronize unnecessary privileged or service accounts by default.
4. Configure the organization's approved sign-in method. Password Hash Synchronization is a common baseline, but the choice depends on the authentication architecture.
5. Run the initial synchronization and verify the users and security groups in Entra ID.
6. Confirm UPN, mail, display name, account enabled state and group membership.
7. Review Entra Connect / Cloud Sync health and export errors before moving to Cisco provisioning.

Do not treat an object appearing in Entra ID as proof that every attribute or group membership required by Secure Access has synchronized.

## 4. Configure Entra ID → Secure Access provisioning (SCIM)

### Generate the SCIM connection details in Secure Access

1. Sign in to Cisco Secure Access with the required Full Admin role.
2. Navigate to **Connect → Users, Groups and Endpoint Devices**.
3. Open **Configuration Management → Integrate Directory**.
4. Select **Identity Provider** as the provisioning method.
5. Choose **Entra ID** and give the integration a clear name, such as `ABC-Entra-ID`.
6. Generate the SCIM token.
7. Securely record the API Identity URL and token. Do not place the token in source control, tickets, screenshots or this repository.

### Create the Entra enterprise application

1. Open Microsoft Entra admin center → **Enterprise applications**.
2. Add **Cisco User Management for Secure Access** from the Entra application gallery.
3. Open **Provisioning** and select the automatic provisioning configuration.
4. Enter the Secure Access API Identity URL as the Tenant URL and the SCIM token as the Secret Token.
5. Test the connection.
6. Review user and group attribute mappings and matching properties.
7. Assign the intended users/groups. Cisco recommends assigning a dynamic **All Users** group to ensure all intended users are provisioned, with additional groups assigned for group-based policy.
8. Save and start provisioning.
9. Review provisioning logs and verify users and groups in Secure Access.

### Documented attribute mappings

| Secure Access SCIM attribute | Entra ID source attribute |
|---|---|
| `userName` | `userPrincipalName` |
| `active` | `Not([IsSoftDeleted])` |
| `displayName` | `displayName` |
| `name.givenName` | `givenName` |
| `name.familyName` | `surname` |
| `name.formatted` | `Join(" ", [givenName], [surname])` |
| `externalId` | `objectId` |
| Group `displayName` | `displayName` |
| Group `externalId` | `objectId` |
| Group `members` | `members` |

Use the mappings documented for the current Cisco enterprise application. If modifying a matching property, confirm that the target application supports filtering by that attribute; otherwise update operations can fail or create duplicate identities.

## 5. Important limits and design cautions

| Item | Cisco-documented behavior / design implication |
|---|---|
| Group limit | Maximum 1,000 groups from Entra ID; the same limit does not apply to the number of users |
| Initial provisioning | Large user/group imports can take several hours |
| Incremental updates | Entra normally synchronizes changes about every 40 minutes; an update can take up to one hour |
| Nested groups | Entra does not support nested group membership for group-based assignment to SaaS applications in this provisioning flow |
| Guest users | Guest accounts can be provisioned into the same Secure Access user group as other Entra-provisioned users; validate guest policy scope and exclude guests if they should not inherit workforce access |
| SCIM token | Cisco recommends refreshing the token at least every 90 days; update Entra immediately after generating the replacement |
| Multiple provisioning sources | Do not concurrently synchronize the same users/groups through Entra SCIM and the Cisco AD Connector; Cisco warns this can cause inconsistent access-rule enforcement |
| Group object identity | A group re-provisioned from another source may be a different policy object even if the display name is identical; review and update policy references during migrations |

For IP-to-user mapping, Cisco documents a requirement for the on-premises AD Connector because Entra ID does not hold the private IP-to-AD-user mappings. For VPN machine-tunnel device identities, use the documented AD Connector or Identities Registration API workflow and match the certificate identifier to the provisioned endpoint-device record. Keep device identity provisioning distinct from overlapping user/group provisioning.

## 6. Configure authentication separately (SAML)

SCIM makes the user and group available to Secure Access. It does not authenticate the VPN session.

For a user VPN tunnel:

1. Configure Microsoft Entra ID as the SAML identity provider for the applicable Secure Access VPN profile.
2. Exchange the service-provider and identity-provider metadata using the current Cisco procedure.
3. Configure the Entra enterprise application / claims according to the Cisco VPN SAML requirements.
4. Decide whether external-browser authentication is required for the endpoint sign-in experience.
5. Enforce MFA through the approved Entra authentication policy.
6. Ensure the SAML NameID / returned username matches the provisioned Secure Access user identifier.
7. Test with a representative user and confirm that Secure Access applies the expected group-based access policy.

Do not assume email, UPN and SAM account name are interchangeable. If the provisioned SCIM `userName` is the UPN, configure the SAML identifier to return that same value or deliberately change both sides to a mutually supported matching attribute.

## 7. Joiner / mover / leaver validation

| Test | Expected result | Evidence to collect |
|---|---|---|
| Create a test user in AD | User appears in Entra after directory sync | AD object, sync health, Entra user |
| Add user to HR group | Membership appears in Entra | Group membership and sync result |
| Provision to Secure Access | User and group appear in Secure Access | Entra provisioning logs and Secure Access directory |
| Authenticate with SAML | User signs in as the matching provisioned identity | Entra sign-in log and Secure Access authentication event |
| Apply HR policy | HR member is allowed only to approved HR destinations | Policy match and positive/negative test |
| Move user from HR to Finance | Old HR membership is removed and new membership appears after sync/provisioning | Both directory group states and Secure Access policy result |
| Disable user in AD | Disabled state propagates through Entra and Secure Access provisioning | AD, Entra and SCIM lifecycle logs |
| Revoke immediate access | Active VPN sessions are separately terminated if immediate revocation is required | Session disconnect record and subsequent denial |

Provisioning is asynchronous. Do not use an arbitrary short wait as the pass/fail criterion; inspect sync and provisioning status and account for the documented update interval. Disabling a user does not necessarily terminate an already established VPN session immediately. Include active-session termination in urgent offboarding procedures.

## 8. Troubleshooting by layer

| Symptom | Likely layer | Checks |
|---|---|---|
| User absent from Entra | AD → Entra sync | OU/filter scope, UPN, sync service health, export errors, duplicate attributes |
| User in Entra but absent from Secure Access | SCIM provisioning | Enterprise app assignment, provisioning scope, token validity, Tenant URL, mapping, provisioning logs |
| User exists but group absent | Group provisioning | Group assignment, group push/mapping, nested membership limitation, 1,000-group limit |
| User provisioned but SAML login fails | Authentication | SAML metadata, signing certificate, audience/ACS values, claim/NameID, MFA, clock and sign-in logs |
| SAML login succeeds but wrong policy applies | Identity matching / authorization | Returned identifier vs SCIM userName, effective group membership, policy object and rule order |
| Group change not reflected yet | Sync cadence | AD sync health, Entra provisioning logs, last cycle, nested group behavior |
| Duplicate users/groups appear | Provisioning source conflict | Check for same objects provisioned by both AD Connector and Entra SCIM; stop overlap and reconcile policy references |
| User disabled but session still works | Session lifecycle | Confirm identity disablement propagated, then disconnect active VPN sessions separately |

## 9. Security and operational controls

- Use least-privilege administrative roles for configuration and operations.
- Protect SCIM tokens as secrets and rotate at least every 90 days per Cisco guidance.
- Limit provisioning scope to workforce identities required by Secure Access.
- Review guest users, service accounts, privileged accounts and nested groups explicitly.
- Use stable identifiers and document which system owns each attribute.
- Keep a change record for group rename, group recreation, source migration and policy-object replacement.
- Test both allow and deny cases after any mapping or group change.
- Capture timestamps, correlation identifiers and sanitized logs; never store passwords, tokens, private keys or unredacted customer data in Git.

## Official references

- [Cisco Secure Access — Provision Users and Groups from Microsoft Entra ID](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/identity-providers-intro/provision_users_and_groups_from_microsoft_entra_id.html)
- [Cisco Secure Access Design Guide — Identity and VPNaaS](https://www.cisco.com/c/en/us/solutions/collateral/cisco-validated/security/csa-design-guide.html)
- [Cisco Secure Access — Provision Users, Groups, and Endpoint Devices from Active Directory](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/provisioning-active-dir-intro/provision_users_groups_and_endpoint_devices_from_active_directory.html)
- [Microsoft Entra Connect Sync documentation](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/whatis-azure-ad-connect)

**Review date:** 31 December 2026. Verify licensing, supported attributes, UI labels, service limits and tenant behavior against the live vendor documentation before production changes.
