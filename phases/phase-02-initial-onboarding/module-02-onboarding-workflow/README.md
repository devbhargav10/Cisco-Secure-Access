# Module 2: Onboarding Workflow

Recommended sequence is dependency-driven, not a universal Cisco click-path. Verify exact UI steps in current product documentation.

1. Confirm tenant, scope, package and regional requirements.
2. Define intended architecture and traffic coverage.
3. Inventory identity sources, groups and authentication.
4. Plan branch connectivity, routing, DNS and steering.
5. Define private applications and connector placement.
6. Configure policies with narrow scope.
7. Validate using positive and negative test cases.
8. Review logs, tune, document exceptions and rollback.

```mermaid
flowchart TD
 Scope[Scope and tenant readiness] --> Design[Design identity/network/app paths]
 Design --> Setup[Configure prerequisites and connections]
 Setup --> Identity[Integrate identity]
 Identity --> Resources[Define resources and steering]
 Resources --> Policy[Build policy]
 Policy --> Validate[Validate allow/deny and events]
 Validate --> Tune[Review and tune]
 Tune --> Handover[Document operational handover]
```

## ABC Corp phased pilot
Start with a small IT pilot group and test accounts. Validate branch and remote access independently. Add HR-only access tests and web steering tests. Expand gradually only after evidence and rollback are understood.
