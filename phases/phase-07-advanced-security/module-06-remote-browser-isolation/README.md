# Module 6 — Remote Browser Isolation

**Completed study — 9 December 2026.** Study completion only; no live tenant deployment or verification is implied.

## 1. Purpose and security model
Remote Browser Isolation (RBI) reduces endpoint exposure to risky web content by executing/rendering the browsing session in an isolated environment rather than treating the local endpoint as the trusted execution boundary. The user interacts with the rendered session. RBI is complementary to SWG, DNS security, TLS inspection, DLP, malware protection and identity-aware policy; it does not replace them.

## 2. Request and enforcement flow
1. User/device generates a web request.
2. Traffic steering sends the request through the expected Secure Access path.
3. Identity, destination/category and policy scope are evaluated.
4. A matching internet-access rule selects the documented isolate action.
5. The browser session is handled through the isolation service.
6. User interaction and permitted transfers follow the configured/documented controls.
7. Activity and security events provide evidence of the decision.

Conceptual flow:

```mermaid
flowchart LR
 U[User browser] --> S[Traffic steering / SWG]
 S --> P[Identity and destination policy]
 P -->|Isolate action| R[Remote Browser Isolation]
 P -->|Other permitted action| W[Normal web access path]
 R --> X[Isolated browser session]
 X --> U
 S --> E[Activity and security telemetry]
 R --> E
```

## 3. Policy design
- Define the destinations/categories and user groups that require isolation.
- Confirm rule order and precedence; broad allow rules can shadow specific isolate rules.
- Keep exceptions narrow, documented and approved.
- Separate isolation policy from DLP, malware and acceptable-use decisions.
- Validate the expected action in event evidence; do not infer isolation from a page merely loading.
- Confirm feature availability, licensing, supported browser/application behavior and tenant-specific prerequisites in current Cisco documentation.

## 4. User experience and data movement
Isolation changes where browser content executes. Evaluate latency, compatibility, authentication flows, downloads, uploads, clipboard/print behavior and other transfer paths against the documented feature controls. Do not assume every transfer channel is blocked or permitted by default. Test the actual workflow and communicate the user experience before broad deployment.

## 5. Troubleshooting
If a destination is not isolated:
1. Confirm exact URL/FQDN, user, device and timestamp.
2. Verify traffic traverses Secure Access rather than direct egress or a bypass path.
3. Check destination classification and rule match.
4. Inspect rule order, scope and isolate action.
5. Correlate internet-access and isolation events.
6. Compare a working and failing destination with one variable changed at a time.

If a destination is unexpectedly isolated, inspect broad category/destination rules and precedence before creating an exception. If the session is slow or incompatible, isolate whether the cause is network path, DNS, authentication, application compatibility or the isolated session itself.

## 6. ABC Corp scenario
ABC Corp wants unknown/high-risk web destinations isolated for remote Windows users while known business SaaS remains usable under normal SWG policy. Design a scoped isolate rule for the approved risk category/user scope, confirm steering, preserve explicit business exceptions and test both isolated and non-isolated destinations. Verify the rule decision and event trail. This is a proposed design, not a tenant configuration.

## 7. Knowledge check
- **Does RBI replace SWG?** No. It is a complementary execution-isolation control.
- **Why can a user bypass isolation?** Traffic may not traverse the expected enforcement path, or policy scope/order may not match.
- **Why check rule order?** An earlier broader rule may shadow the intended isolate rule.
- **Does an isolate decision prove DLP blocked uploads?** No. DLP and transfer controls require separate validation.
- **What proves isolation occurred?** The documented isolation decision/session evidence correlated with the request, not merely the user report.

## References
- [About Isolated Destinations](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/internet-access-rules-intro/about_isolated_destinations.html)
- [Cisco Secure Access Help Center](https://securitydocs.cisco.com/secure-access-sub-landing-page)
