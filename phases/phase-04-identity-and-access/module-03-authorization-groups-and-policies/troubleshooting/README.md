# Authorization Troubleshooting

```mermaid
flowchart TD\ Denied[Unexpected deny or allow] --> Identity[Confirm authenticated user]
 Identity --> Group[Verify current groups and sync]
 Group --> Resource[Confirm requested resource/destination]
 Resource --> Rule[Inspect applicable rule/conditions]
 Rule --> Path[Confirm path and bypass possibility]
 Path --> App[Check application authorization]
 App --> Evidence[Capture event and retest]
```

For unexpected allow, check stale/broad group membership, overly broad rules, alternate paths and app exposure. For unexpected deny, verify identity/group freshness, resource definition, conditions and path.
