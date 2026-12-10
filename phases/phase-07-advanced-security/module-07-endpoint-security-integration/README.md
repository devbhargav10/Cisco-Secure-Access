# Module 7 — Endpoint Security Integration

**Completed study — 9 December 2026.** Study completion only; no live integration or tenant verification is implied.

## 1. Purpose
Endpoint security integration adds device context to access decisions. Identity tells the service who is requesting access; endpoint posture and security signals provide information about the device; authorization determines whether that identity/device combination can access a resource.

**Authentication ≠ device trust ≠ authorization.** A valid login does not prove that the device is compliant or that the user is entitled to a private application.

## 2. Conceptual decision flow

```mermaid
flowchart TD
 U[User requests application] --> I[Identity authentication]
 I --> D[Associate user and endpoint]
 D --> P[Collect posture / security signals]
 P --> F{Signal available and fresh?}
 F -- No --> R[Apply configured missing-signal behavior]
 F -- Yes --> C{Posture meets requirements?}
 C -- No --> M[Remediate or deny according to policy]
 C -- Yes --> A[Evaluate resource authorization]
 A -->|Allowed| X[Grant scoped access]
 A -->|Denied| N[Block access]
 R --> L[Record decision and evidence]
 M --> L
 X --> L
 N --> L
```

This is a conceptual decision model. Exact signals, integrations and fail-open/fail-closed behavior depend on supported product capabilities and tenant configuration.

## 3. Endpoint signal lifecycle
1. **Enrollment/registration:** establish the supported endpoint identity and integration relationship.
2. **Collection:** endpoint agent/client or integration supplies the supported posture/security attributes.
3. **Association:** correlate endpoint identity with the authenticated user and session.
4. **Evaluation:** assess configured requirements such as OS/version, firewall or other supported security state.
5. **Policy consumption:** an access policy references the relevant posture context.
6. **Decision:** allow, deny or apply the documented remediation/missing-signal behavior.
7. **Refresh:** updated endpoint state must be collected and evaluated; stale signals should not be assumed healthy.

## 4. Design considerations
- Verify supported operating systems, agent/client versions and licensing.
- Define device identity and user-device association.
- Select posture requirements that are measurable and supportable.
- Decide how missing, stale or unavailable signals are handled; do not silently equate unknown with compliant.
- Scope policies to the correct user groups, devices and private resources.
- Provide user-facing remediation steps and an escalation path.
- Consider privacy, data minimization, endpoint ownership and change management.
- Validate behavior for managed, unmanaged, unhealthy and telemetry-unavailable devices.

## 5. Troubleshooting sequence
1. Confirm endpoint agent/client is installed, running, registered and supported.
2. Verify device identity and user association.
3. Check last check-in, signal timestamp and telemetry freshness.
4. Inspect the exact posture requirement and reported value.
5. Distinguish failed posture from missing/stale telemetry.
6. Confirm the access policy consumes the signal and applies to this resource/session.
7. Check rule precedence, alternate access paths and broader allow rules.
8. Remediate the endpoint, refresh/re-evaluate posture and retest.
9. Correlate endpoint, identity, posture and access events.

## 6. ABC Corp scenario
A remote Windows user authenticates successfully but the device firewall posture fails. The user requests the private HR application. Verify the session path, endpoint identity, signal freshness, exact firewall posture result, HR group membership and private-access policy. The policy should enforce the approved posture requirement for HR rather than assuming authentication is sufficient. After remediation, confirm a fresh posture result and successful authorized access. Test an unauthorized group and a device with missing telemetry as negative cases. This is an illustrative design, not a tenant configuration.

## 7. Knowledge check
- **Does successful authentication prove device compliance?** No; identity and posture are separate signals.
- **What is the difference between failed and missing posture?** Failed means a signal was evaluated and did not meet the requirement; missing means it was unavailable or not received.
- **Why does signal freshness matter?** A stale status may no longer represent current endpoint condition.
- **Why can a compliant device still be denied?** User/resource authorization, policy scope, routing or another control may deny access.
- **What should happen after remediation?** Obtain a fresh supported posture evaluation and validate the access decision and event evidence.

## References
- [Manage Zero Trust Access Posture Profiles](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/zero-trust-access-intro/manage_zero_trust_access_posture_profiles.html)
- [Manage Client-Based Zero Trust Access](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/zero-trust-access-intro/manage-client-based-zta-overview.html)
- [Cisco Secure Access Help Center](https://securitydocs.cisco.com/secure-access-sub-landing-page)
