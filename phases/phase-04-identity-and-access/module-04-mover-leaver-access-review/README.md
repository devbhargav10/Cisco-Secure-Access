# Module 4: Mover, Leaver and Access Reviews

This is an identity lifecycle control scenario. HR transfers an employee from HR to Finance. Expected access must change, not merely their display title.

## Mover (HR → Finance)
1. HR/change ticket confirms effective date and target role.
2. Remove the user from the HR access group.
3. Add the user to Finance group(s).
4. Verify provisioning/sync completed and group state is current.
5. Test HR Portal access denial.
6. Test Finance access according to new role.
7. Review existing sessions, token/session revocation behavior and application-side permissions.
8. Save evidence and close change.

## Leaver
Disable identity using the organization process, remove/deprovision access, address active sessions, app credentials and permissions, and verify denied access through relevant paths. Exact session invalidation behavior must be confirmed for each service/application.

```mermaid
flowchart TD
 HRChange[Approved HR role change] --> Remove[Remove HR group]
 Remove --> Add[Add Finance group]
 Add --> Sync[Confirm identity sync]
 Sync --> TestOld[Test HR Portal: expect deny]
 TestOld --> TestNew[Test Finance resource: expected outcome]
 TestNew --> Sessions[Review existing sessions and app permissions]
 Sessions --> Evidence[Record evidence and approval]
```

## Evidence checklist
Ticket/approval, user identifier, before/after groups, synchronization timestamp, test results for old/new resources, session review, application authorization and event screenshots/log exports (avoid storing secrets or unnecessary personal data).
