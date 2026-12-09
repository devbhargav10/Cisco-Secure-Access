# Lesson 6 — Private Access Rules and Policy Evaluation


## Rule structure

A Private Access Rule brings together:
- **Source:** who is requesting access?
- **Destination:** which private resource is requested?
- **Conditions:** what endpoint or other requirements apply?
- **Action:** allow or block.
- **Security controls and logging:** what additional protections and visibility apply?

## Least-privilege example

| Source | Destination | Decision |
|---|---|---|
| HR | HR Portal | Allow |
| Finance | Finance App | Allow |
| Finance | HR Portal | Block |
| IT | HR Portal | Deny unless explicitly approved |

Avoid a broad rule such as “allow all authenticated employees to all private resources.”

## Rule order

Rule evaluation depends on the current Access Policy enforcement model. Private destinations are blocked by default until explicitly permitted. Rule order and broad matches matter, but do not assume generic firewall first-match semantics without checking the tenant's current ZTA policy model.

## Endpoint posture

Authentication answers who the user is. Posture helps evaluate whether the device meets configured requirements, such as supported OS version, firewall state or disk encryption.

A posture profile in a private access rule is a matching condition. If the device does not meet it, that rule may not match and the default private access behavior can block traffic. A posture profile is not a substitute for endpoint security enforcement.

## Unexpected allow investigation

- Is there a broad allow rule?
- Is the intended deny rule correctly scoped and prioritized for the tenant's enforcement model?
- Is the correct group the source?
- Is the correct resource the destination?
- Is the rule enabled?
- Are overlapping resources or destination entries causing a different match?

## Unexpected block investigation

- Is the allow rule enabled?
- Is group membership correct?
- Does source and destination match?
- Does the device meet the posture profile?
- Which explicit rule or default-block behavior is recorded in the event?
- Is the resource enabled for the requested connection method?
- Is default behavior blocking unmatched traffic?


## Current rule evaluation and default-block model
Cisco's current Private Access Rules guidance says traffic to private destinations is blocked by default until an allow rule is configured. Cisco's ZTA documentation also describes a broad-match enforcement model for new ZTA customers: traffic steering/interception determines whether ZTA handles the request, then the Access Policy evaluates explicit rules, matching criteria and rule order. Do not assume a generic firewall first-match model applies identically to every tenant or policy generation. Inspect the matched rule, default-block reason and current tenant behavior.

```mermaid
flowchart TD
 A[Request to private destination] --> B{Traffic steering intercepts it?}
 B -->|No| C[Not handled by this ZTA path]
 B -->|Yes| D[Access Policy evaluation]
 D --> E{Explicit rule matches and permits?}
 E -->|Yes| F[Permit scoped resource access]
 E -->|No matching allow / explicit deny| G[Default block or configured deny]
 F --> H[Application authentication and authorization]
 G --> I[Record matched/default block evidence]
```

Rule order and broad matches still matter, but diagnose the effective rule evaluation in the tenant rather than assuming that a broad allow always wins solely because it appears earlier.
