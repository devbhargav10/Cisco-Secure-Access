# ABC Corp — traffic flows

## HR private app

```mermaid
sequenceDiagram
 participant U as HR user
 participant ID as Identity provider
 participant SA as Secure Access
 participant RC as Resource Connector
 participant APP as HR portal
 U->>SA: Request HR portal
 SA->>ID: Validate identity/group context
 ID-->>SA: Identity attributes
 SA->>SA: Evaluate private resource policy
 alt HR group and policy permits
  SA->>RC: Permitted private path
  RC->>APP: Connect to HR portal
  APP-->>RC: Application response\n  RC-->>SA: Return over established private path\n  SA-->>U: Return response
 else Not authorised
  SA-->>U: Deny access
 end
```

## Web browsing

```mermaid
flowchart LR
 E[Branch or remote endpoint] --> S[Configured traffic steering]
 S --> W[Secure Web Gateway]
 W --> P[Web policy / eligible inspection]
 P -->|Allow| I[Internet]
 P -->|Block| D[Block]
 P --> L[Events]
```

Troubleshoot in order: identity, groups/provisioning, steering, resource mapping, policy match/precedence, connector health/reachability, DNS/TLS and logs.