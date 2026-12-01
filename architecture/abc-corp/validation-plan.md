# ABC Corp Validation Plan

This is a proposed test plan for an approved lab or tenant. Run tests only with authorization and an agreed change window.

| Test | Expected result | Evidence to capture |
|---|---|---|
| HR user to HR Portal | Allowed | User/group, matched rule, connector path, application response |
| Finance user to HR Portal | Denied | Group membership, policy event, application result |
| HR user to Finance app | Denied by default | Matched rule and denial evidence |
| Branch web access | SWG only if traffic is steered | Steering evidence and web event |
| Remote HR user | Private app access according to ZTNA policy | Client state, identity, rule, connector and app response |
| Connector unavailable | Documented fail/alternate-path behaviour | Connector status and controlled access test |
| HR-to-Finance mover | Old HR access removed; Finance access as approved | Group sync, policy, active-session and app checks |
| Leaver | Access revoked as designed | IdP status, sessions, policy and app checks |
| DLP monitor test | Sensitive-data event generated where supported | Test file, policy match and event |
| DLP block test | Transfer blocked where configured | Policy action, event and user-visible outcome |

```mermaid
flowchart TD
  Start[Approved validation window] --> Positive[Positive access tests]
  Start --> Negative[Negative access tests]
  Positive --> Evidence[Collect identity, path, policy and app evidence]
  Negative --> Evidence
  Evidence --> Compare[Compare results with requirements]
  Compare --> Pass{All expected results met?}
  Pass -- Yes --> Record[Record evidence and close test]
  Pass -- No --> Fix[Investigate and remediate]
  Fix --> Retest[Retest affected scenarios]
  Retest --> Evidence
```

Record timestamp, test identity, source network, destination, client state, policy result and application-side outcome for each test.
