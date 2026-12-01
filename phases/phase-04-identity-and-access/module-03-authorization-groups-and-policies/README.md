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
flowchart TD\ Request[Access request] --> Identity[Authenticated identity]
 Identity --> Group[Provisioned group/context]
 Group --> Resource[Requested destination/resource]
 Resource --> Conditions[Applicable conditions]
 Conditions --> Policy[Authorization decision]
 Policy -->|Allow| Grant[Scoped access]
 Policy -->|Deny| Block[Denied outcome]
 Grant --> AppAuth[Application-level authorization]
```

Test expected permits and denials with separate test identities and retain matched-rule evidence. Secure Access authorization and application authorization are complementary.
