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

A broad allow rule placed before a specific deny may match traffic before the deny is evaluated. Put narrow, high-priority restrictions before broader allow rules, and define safe default behavior.

The course material notes that private destinations are blocked by default and rule order affects which rule handles traffic. Confirm current product semantics and rule behavior before implementation.

## Endpoint posture

Authentication answers who the user is. Posture helps evaluate whether the device meets configured requirements, such as supported OS version, firewall state or disk encryption.

A posture profile in a private access rule is a matching condition. If the device does not meet it, that rule may not match and the default private access behavior can block traffic. A posture profile is not a substitute for endpoint security enforcement.

## Unexpected allow investigation

- Is there a broad allow rule?
- Is the intended deny rule below it?
- Is the correct group the source?
- Is the correct resource the destination?
- Is the rule enabled?
- Are overlapping resources or destination entries causing a different match?

## Unexpected block investigation

- Is the allow rule enabled?
- Is group membership correct?
- Does source and destination match?
- Does the device meet the posture profile?
- Is another rule matching first?
- Is the resource enabled for the requested connection method?
- Is default behavior blocking unmatched traffic?
