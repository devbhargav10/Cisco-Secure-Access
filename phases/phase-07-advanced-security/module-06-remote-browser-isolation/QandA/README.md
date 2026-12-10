# Module 6 — Remote Browser Isolation Q&A

**Study completed: 9 December 2026.** These answers record conceptual study, not tenant verification.

1. **What risk does RBI reduce?** It moves browser execution/rendering into an isolated environment for supported sessions, reducing direct exposure of the endpoint to risky web content.
2. **Does RBI replace SWG?** No. SWG policy still governs eligible web access; RBI is an isolation action for matching destinations.
3. **What must be true before an isolate rule can work?** The request must traverse the supported Secure Access path, match the intended identity/destination scope and reach an applicable Internet Access rule with the isolate action.
4. **Why might the destination open in a normal local browser?** Steering may bypass Secure Access, the destination may not match, a higher-priority rule may apply, or the feature/path may be unsupported.
5. **Does an isolated session automatically block downloads, uploads or clipboard?** Do not assume so. Validate the actual profile controls and supported behavior for the tenant and application.
6. **Does isolation prove DLP inspected a transfer?** No. DLP coverage, content visibility and enforcement must be verified independently.
7. **What should be correlated when an isolated page is slow?** DNS and steering path, user/device, destination, authentication, isolation/session evidence and application compatibility.
8. **How should an unexpected isolation decision be handled?** Identify the matched category/destination rule and precedence; use a narrow approved exception rather than weakening broad isolation.
9. **What is the best positive/negative test?** Use an approved test destination expected to isolate and a business destination expected to use normal access, then verify both decisions in events.
10. **What is the main operational caveat?** RBI changes user experience and application behavior; test authentication, downloads, uploads and business workflows before broad rollout.

## ABC Corp scenario

A remote Windows employee visits an unknown file-sharing site. Verify remote traffic steering, user/device context, destination classification, Internet Access rule order and isolate action. Confirm the isolation decision in the relevant event/session evidence. Separately test whether a synthetic sensitive upload is covered by Real Time DLP; isolation alone is not proof of DLP enforcement.
