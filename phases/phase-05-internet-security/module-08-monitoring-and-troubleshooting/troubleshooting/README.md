# Module 8 — Internet Security Monitoring and Troubleshooting — Troubleshooting

## Investigation sequence
1. Set a narrow time range and identify user, device, source, destination and application.
2. Search the relevant event/report type; do not expect every service to log identically.
3. Compare action/verdict, matched rule, profile and event details.
4. Correlate endpoint, DNS, proxy, tunnel and destination evidence.
5. Record time zone, event ID and any reporting delay.

## Decision tree
```mermaid
flowchart TD
 A[Expected event missing or unclear] --> B[Confirm time range and time zone]
 B --> C{Correct report and event type?}
 C -->|No| D[Select relevant report and filters]
 C -->|Yes| E{Traffic reached service?}
 E -->|No| F[Investigate steering and bypass]
 E -->|Yes| G[Review identity, destination, rule and action]
 G --> H{Event indicates enforcement?}
 H -->|No| I[Distinguish Monitor/Allow from Block]
 H -->|Yes| J[Correlate client result and destination response]
```

## Evidence hygiene
Keep the original event ID, timestamps, user/device identifiers, filters used, export time and relevant configuration snapshot. A dashboard aggregate is not a substitute for transaction-level evidence.
