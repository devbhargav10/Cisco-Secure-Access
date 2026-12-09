# Module 5 — Internet Access Rules and Policy Evaluation — Troubleshooting

## Unexpected allow
- Confirm the actual user/group and destination classification in the event.
- Check whether the expected rule is enabled and in scope.
- Review rule order, broad matches, exclusions and default behavior for the tenant's current policy model.
- Verify whether the event is Monitor/Allow or a true enforced block.

## Unexpected block
- Confirm the matched rule, action, identity and destination.
- Check group membership, time/day conditions, category and profile.
- Review exceptions, rule precedence and endpoint posture where used.
- Reproduce with a known-good allowed identity and destination.

## Decision tree
```mermaid
flowchart TD
 A[Unexpected internet access result] --> B{Traffic reaches Secure Access?}
 B -->|No| C[Investigate steering and bypass]
 B -->|Yes| D[Identify user, device, destination and event]
 D --> E[Find matched rule, profile and action]
 E --> F{Action matches expected policy?}
 F -->|No| G[Correct scope, order, exception or action]
 F -->|Yes| H[Check enforcement result and client behavior]
 G --> I[Retest allow and deny cases]
 H --> I
```

Record the matched rule and event ID before changing policy. Do not infer policy behavior from rule names alone.
