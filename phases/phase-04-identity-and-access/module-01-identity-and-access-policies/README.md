# Module 1 — Identity, groups and access policies

- Authentication validates identity.
- Provisioning synchronises users/groups/attributes into connected services.
- Authorisation evaluates the requested resource and action.
- Group membership and policy scope must match business roles.
- Sync delay or incorrect group mapping can cause stale/unexpected access.
- Overlapping group memberships can cause unexpected rule matches.

```mermaid
flowchart LR
 DIR[Directory / IdP] --> SYNC[Provisioning / sync]
 SYNC --> ID[Identity context]
 ID --> RULE[Access policy]
 RULE -->|Authorised| APP[Application]
 RULE -->|Not authorised| DENY[Deny]
```