# Module 3: Authorization, Groups and Policies

Authorization decides whether an authenticated identity may perform/access the requested resource. Scope rules using appropriate groups, destinations/resources and documented conditions. Prefer least privilege; avoid broad rules and verify exact rule-order behavior from current documentation.

## ABC Corp intended access matrix
| Group | HR Portal | Finance resource |
|---|---|---|
| HR | Allow | Deny unless approved |
| Finance | Deny | Allow |
| IT | Explicit approval | Explicit approval |
| Contractor | Temporary scoped access | Deny by default |

```mermaid
flowchart TD
 Request[Access request] --> Identity[Authenticated identity]
 Identity --> Group[Provisioned group/context]
 Group --> Resource[Requested destination/resource]
 Resource --> Conditions[Applicable conditions]
 Conditions --> Policy[Authorization decision]
 Policy -->|Allow| Grant[Scoped access]
 Policy -->|Deny| Block[Denied outcome]
 Grant --> AppAuth[Application-level authorization]
```

Test expected permits and denials with separate test identities and retain matched-rule evidence. Secure Access authorization and application authorization are complementary.


## Consolidated identity-to-policy troubleshooting

Unexpected access can result from stale provisioning, incorrect group mapping, overlapping group membership, broad rule scope or unexpected rule precedence. Confirm the identity and its current group context first, then inspect the requested resource, matching conditions, rule order and final action. Test both allowed and denied identities. Authentication success does not grant blanket authorization, and application-side permissions remain a separate control.

```mermaid
sequenceDiagram
 participant U as User
 participant ID as IdP / identity source
 participant SY as Provisioning
 participant SA as Secure Access
 participant APP as Application
 U->>ID: Authenticate
 ID-->>U: Authentication result
 ID->>SY: User/group source data
 SY->>SA: Provisioned identity context
 U->>SA: Request resource
 SA->>SA: Match identity, groups, conditions and rule order
 alt Policy allows
  SA->>APP: Forward permitted request
  APP->>APP: Evaluate application authorization
  APP-->>U: Application result
 else Policy denies
  SA-->>U: Deny and log decision
 end
```
