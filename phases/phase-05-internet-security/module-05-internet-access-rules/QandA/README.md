# Module 5 — Internet Access Rules and Policy Evaluation — Knowledge Check

1. **What information commonly determines an internet access rule match?**
   - Depending on the rule type: identity/group, destination or category, traffic context, security profile and configured conditions.
2. **Why should rules be scoped narrowly?**
   - Narrow scope reduces unintended access, overblocking and policy interactions between departments or applications.
3. **Does an event prove a request was blocked?**
   - Not by itself. Check the event's action/verdict and corroborate with enforcement evidence and user-visible outcome.
4. **What should you inspect when the wrong rule appears to apply?**
   - User/group context, destination classification, rule enablement, exclusions, policy order and the actual matched-rule details.
5. **Why test both allowed and denied cases?**
   - Positive tests prove intended access works; negative tests prove unauthorized identities or destinations are actually denied.
6. **What is a safe policy rollout?**
   - Baseline requirements, monitor/tune where available, test representative identities and destinations, enforce gradually, and maintain an owned exception and rollback process.
