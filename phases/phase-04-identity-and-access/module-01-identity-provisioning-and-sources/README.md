# Module 1: Identity Sources and Provisioning

Provisioning is the process that makes user/group attributes available to the service; it is not the same as authenticating a user. Active Directory may remain the source of group membership while a separate IdP provides authentication. Hybrid integrations must be explicitly mapped and verified.

```mermaid
flowchart LR
 AD[Active Directory: users/groups] --> Provision[Provisioning or sync mechanism]
 Provision --> SA[Secure Access identity/group context]
 Entra[Entra ID / configured IdP] --> Auth[Authentication federation]
 Auth --> SA
 SA --> Policy[Access policy evaluation]
 Policy --> App[Resource or service]
```

## ABC Corp identity mapping (example)
| AD group | Intended access scope |
|---|---|
| HR | HR Portal only, as approved |
| Finance | Finance resources |
| IT Administrators | Privileged access explicitly approved |
| General Employees | Standard web access |

Record source of truth for each attribute, group naming, sync timing, deletion behavior, duplicate identities, and who owns membership changes.
