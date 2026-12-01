# Mover/Leaver Troubleshooting

```mermaid
flowchart TD\ AccessPersists[Transferred user still has old access] --> Group[Check old group membership]
 Group --> Sync[Check provisioning freshness]
 Sync --> Rule[Review policy scope and matched rule]
 Rule --> Session[Investigate existing session/token]
 Session --> App[Review application permissions/direct path]
 App --> Verify[Retest old access denied and new access correct]
```

Do not rely on a profile attribute change alone. Confirm actual group membership, sync state, matched rule, active sessions and application authorization.
