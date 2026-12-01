# Lesson 7 — Identity-Based Private Access


## Identity drives the access decision

Priya (HR), Rahul (Finance) and Amit (IT) may all authenticate successfully. Their authorization to the HR Portal should differ according to group membership and policy.

## Illustrative hybrid identity flow

```mermaid
flowchart TD
  AD[On-premises Active Directory] -->|Directory synchronization| ENTRA[Microsoft Entra ID]
  ENTRA -->|Authentication| SA[Cisco Secure Access]
  ENTRA -->|SCIM provisioning| SA
  SA --> U[User and group records]
  U --> P[Private access policy]
```

This is an illustrative architecture. The actual authentication and provisioning design depends on the configured identity provider and provisioning method.

## Keep the operations separate

- Authentication establishes identity.
- Provisioning creates or updates user and group records.
- Authorization determines access to a requested resource.

## Incorrect group membership incident

Rahul is in Finance in AD, but Secure Access shows both Finance and HR. Investigate:
1. AD group membership.
2. Corresponding Entra group membership.
3. Directory synchronization and provisioning logs.
4. SCIM group mapping.
5. Duplicate or mismatched identity records.
6. Actual group membership stored in Secure Access.
7. Which source and destination matched the access rule.

Do not change policy to compensate for incorrect identity data. One identity can legitimately belong to multiple groups, so multiple memberships do not automatically mean duplicate accounts.

## Joiner, mover, leaver

| Event | Required outcome |
|---|---|
| Joiner | Create identity, provision required groups and grant appropriate access |
| Mover | Update department/group memberships and recalculate access |
| Leaver | Disable identity, remove access and revoke/terminate applicable sessions |

For a leaver, do not rely only on waiting for SCIM. Apply immediate access containment and verify existing sessions and application access.
