# Provisioning Troubleshooting

```mermaid
flowchart TD\ WrongGroup[Group/user incorrect in policy] --> Source[Confirm source of truth]
 Source --> Membership[Check directory membership]
 Membership --> Sync[Check sync status/freshness]
 Sync --> Attribute[Verify user attributes and group mapping]
 Attribute --> Identity[Confirm service identity record]
 Identity --> Policy[Re-evaluate matched rule]
```

Check identity mapping, sync health/timing, duplicate or stale entries, group names, membership and event context. Don't change policy to compensate for stale identity data without diagnosing it.
