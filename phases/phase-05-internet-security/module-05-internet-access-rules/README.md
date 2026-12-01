# Module 5.5 — Internet Access Rules and Policy Evaluation


## Why centralized internet rules are needed

ABC Corp needs different controls for HR, Finance, IT and general employees. Centralized rules avoid configuring every endpoint individually.

A request can be evaluated using identity, group, destination URL/domain/category, traffic context and configured security conditions. The resulting action may allow, block or apply inspection/security controls.

## Rule anatomy

- **Conditions:** determine when a rule applies.
- **Action:** determines what happens when it matches.
- **Scope:** identifies the users, groups, destinations or traffic covered.
- **Order/precedence:** determines which applicable rule is evaluated or selected according to the specific policy type.

Do not assume every Secure Access policy type uses one universal top-to-bottom evaluation model. Confirm the rule behavior for the relevant policy.

## Example policy intent

| User group | Destination | Intended decision |
|---|---|---|
| HR | Approved HR services | Allow under policy |
| Finance | Approved finance services | Allow under policy |
| All employees | Known malicious destinations | Block |
| IT | Approved technical destinations | Allow under policy |
| Any group | Unauthorized sensitive-data transfer | Apply relevant data protection controls |

## Investigation questions

1. Is the correct user identity available?
2. Is the user in the expected group?
3. Does the destination match the intended category/domain/URL?
4. Is the rule enabled and in scope?
5. Is another rule or exception affecting the result?
6. Does the action match the intended enforcement?
7. Is the traffic actually traversing the relevant service?

## Design exercise

Write a rule matrix for HR, Finance and IT. Include explicit default behavior, approved exceptions, test cases and the event evidence that will prove each decision.
