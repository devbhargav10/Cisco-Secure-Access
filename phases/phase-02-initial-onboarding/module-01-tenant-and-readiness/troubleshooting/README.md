# Tenant Readiness Troubleshooting

```mermaid
flowchart TD
 Missing[Configuration blocker] --> Tenant[Correct org/tenant?]
 Tenant --> Feature[Feature/package available?]
 Feature --> Requirements[Requirements/inventory complete?]
 Requirements --> Identity[Identity owners and sources known?]
 Identity --> Network[Network/DNS prerequisites known?]
 Network --> Approval[Change and rollback approved?]
 Approval --> Ready[Proceed or track gap]
```

Don't troubleshoot a feature configuration until tenant scope, entitlement and prerequisites are confirmed.
