# ABC Corp Validation Plan

Proposed test plan for an approved lab.

| Test | Expected | Evidence |
|---|---|---|
| HR to HR Portal | Allow | Identity, rule, connector path, app response |
| Finance to HR Portal | Deny | Group and policy event |
| HR to Finance app | Deny by default | Rule event |
| Branch web | SWG if steered | Steering/event evidence |
| Remote HR user | Private ZTA access | Client, identity, rule, app |
| Connector outage | Resilience behavior tested | Connector status and access test |
| HR mover to Finance | Old HR access removed | Group sync, policy, app and session checks |
| Leaver | Access revoked as designed | Identity, sessions, app checks |
| DLP monitor | Detection event | Classification evidence |
| DLP block | Transfer blocked | Policy action and event |

```mermaid
flowchart TD
 Test[Validation] --> Allow[Positive tests]
 Test --> Deny[Negative tests]
 Allow --> Evidence[Collect events and app outcomes]
 Deny --> Evidence
 Evidence --> Review[Compare with requirements]
 Review --> Retest[Remediate and retest]
 Retest --> Review
```