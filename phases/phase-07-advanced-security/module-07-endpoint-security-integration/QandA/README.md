# Module 7 — Endpoint Security Integration Q&A

**Study completed: 9 December 2026.** These answers record conceptual study, not tenant verification.

1. **Does authentication prove that a device is trusted?** No. Authentication establishes the user identity; endpoint posture/security signals describe device state; authorization decides access to a resource.
2. **What is the difference between failed and missing posture?** Failed means an available signal was evaluated and did not meet the requirement. Missing means the signal was unavailable, not collected or not associated.
3. **Why does signal freshness matter?** A stale signal may not describe the endpoint's current condition.
4. **Can a compliant device still be denied?** Yes. The user may lack resource authorization, the rule may not match, the application may be unreachable or another control may deny access.
5. **Can a user with failed posture still reach an application?** Investigate alternate paths, policy scope, rule precedence, cached sessions and broad allow rules; do not assume the posture signal was consumed by the effective policy.
6. **What should be checked when a posture rule blocks a user?** Device identity, supported agent/client health, last check-in, exact attribute/value, profile, user-device association, rule scope and event evidence.
7. **What should happen after remediation?** Collect a fresh supported posture result, ensure it is associated with the correct session, and retest both access and denial cases.
8. **Should missing telemetry always be treated as compliant?** No. Define and test explicit fail-open/fail-closed or alternate behavior according to supported product controls and business risk.
9. **What privacy controls matter?** Minimize collected attributes, document purpose and retention, restrict access to posture data and distinguish managed from personal-device expectations.
10. **What proves endpoint integration is working?** Correlated device identity, current posture result, effective policy decision and access event—not simply an installed agent.

## ABC Corp scenario

A remote employee authenticates successfully but the Windows firewall posture is reported as failing while requesting the private HR application. Confirm the endpoint association and signal timestamp, verify the firewall attribute, check HR group authorization and the policy that consumes posture, then correlate private-access and endpoint evidence. After remediation, obtain a fresh posture evaluation and confirm the expected access decision.
