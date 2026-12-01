# Onboarding Workflow Troubleshooting

```mermaid
flowchart TD\ Deploy[Onboarding test fails] --> Stage[Identify failed stage]
 Stage --> Tenant[Tenant/entitlement]
 Stage --> Identity[Identity/provisioning/authentication]
 Stage --> Network[Network/DNS/steering]
 Stage --> Private[Resource/connector reachability]
 Stage --> Policy[Policy scope/action]
 Stage --> Evidence[Events and application outcome]
 Evidence --> Fix[Correct one layer, retest]
```

Keep a failure record: test ID, user, device, destination, timestamp, expected behavior, observed behavior, evidence, suspected layer, change and retest result.
