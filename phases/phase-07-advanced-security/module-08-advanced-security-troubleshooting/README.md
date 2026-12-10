# Module 8 — Advanced Security Troubleshooting

**Completed study — 10 December 2026.** Study completion does not imply lab completion, production deployment or tenant verification.

## 1. Unified investigation model

Use this sequence: **identity/device context → traffic steering → policy selection → inspection → verdict → enforcement → telemetry/response**. Authentication is not authorization; a configured rule does not prove traffic traversed it; detection does not prove enforcement; and a missing event does not prove no traffic occurred.

Capture an evidence tuple before changing policy:
- Exact timestamp/timezone and safe reproduction steps.
- User/UPN, directory source, group membership and synchronization state.
- Device identity, OS/client/agent version, posture result and signal freshness.
- Application, URL/FQDN, destination IP, protocol, port and direction.
- Path: branch tunnel, remote client, SWG proxy, private access, browser path or bypass.
- Policy/rule name, order, scope, action and last-change time.
- File type/size, archive depth, nesting, encryption and detector/identifier where relevant.
- Result, event/report ID and corroborating IdP, endpoint, SaaS or application logs.

Sanitize evidence. Never commit credentials, tokens, private keys or sensitive file contents.

## 2. Standard troubleshooting workflow

### A. Scope and reproduce
Determine whether the issue affects one user, device, application, file type, location or all users. Compare a known-good and known-bad transaction, changing one variable at a time.

### B. Identity and authorization
Verify authenticated principal, group membership, directory provisioning/synchronization, user-device association and session state. Check overlapping groups, stale membership, incorrect UPN/object mapping and token/session age. Authentication proves identity; authorization decides resource access.

### C. Traffic steering
Confirm client, PAC/proxy, tunnel, DNS and routing send traffic through the intended enforcement point. Check split-tunnel exclusions, direct internet egress, alternate browser paths, unmanaged devices and mobile/ISP paths. A bypass can explain a missing DLP or malware event.

### D. Policy evaluation
Inspect enabled state, scope, rule order/precedence, user/group, destination, application/category, direction, schedule and action. Compare intended and actual matched rules. A broad earlier rule can shadow a specific rule. Distinguish Monitor, Block and Isolate.

### E. Inspection eligibility
Check TLS decryption prerequisites, supported protocol/application, file type/size limits, archive depth, nested objects, encrypted/password-protected files, malformed content, unsupported formats, OCR/extraction limits, and whether the feature inspects request, response or both.

Keep these states distinct:
- **Not inspected:** outside coverage or content unavailable.
- **Inspected, no match:** inspection occurred but detector did not match.
- **Matched, monitored:** recorded/alerted without prevention.
- **Matched and blocked:** enforcement prevented the transaction, supported by event evidence.

### F. Verdict, enforcement and telemetry
For malware, distinguish reputation/hash lookup, static inspection, dynamic sandbox behavior and final verdict. For DLP, distinguish identifier detection/classification from policy action. For AI, distinguish prompt/request inspection, response inspection, AI Guardrails and separate semantic-inspection workflows. For RBI, distinguish isolation from ordinary proxy access.

Use the relevant activity, events, DLP, malware, AI-related, isolation, posture or private-access reports. Correlate user, destination, action, rule, event ID and timestamp with identity-provider, endpoint, SaaS and application logs. Check ingestion delay, retention, filters, report scope and timezone before concluding no event occurred.

### G. Remediate and verify
Make the smallest safe change: correct group membership, repair steering, adjust one rule's scope/order, fix a detector/exception, enable a required inspection prerequisite or remediate endpoint posture. Obtain approval, record before/after state, test positive and negative cases, confirm telemetry and ensure the fix did not create a bypass.

## 3. Feature-specific troubleshooting

### DLP
- Confirm channel (web, SaaS API, email or AI workflow) and traffic path.
- Verify TLS/content visibility and supported application coverage.
- Check file type, size, archive depth, nested files, encryption and extraction/OCR limits.
- Validate built-in/custom identifier, regex, keyword logic, proximity, confidence/threshold and indexing template using synthetic data.
- Do not conflate identification with classification: a pattern identifies data while classification/policy determines sensitivity and handling.
- Check policy direction, application, user/group, destination, precedence and Monitor versus Block.
- Correlate DLP event, matched identifier, rule, action and timestamp.
- Keep exceptions narrow, justified and regression-tested.

Encrypted archives are a visibility limitation, not proof that contents are clean. Do not claim every nested/password-protected object is inspectable.

### File inspection and cloud malware protection
Confirm the transfer uses a supported protocol/application and scanning is enabled. Check whether the file is new/updated and eligible for the documented scan workflow. Compare extension with actual file signature/magic bytes; extensions are not authoritative. Review parsing, archive extraction, nested content and unsupported/encrypted-file handling. Separate hash/reputation from static inspection and dynamic sandbox behavior. Determine whether verdicting/enforcement is inline or delayed and compare transaction/verdict timestamps. Correlate file/hash, verdict, policy action and endpoint telemetry.

### Cisco Secure Malware Analytics
Verify sample identity/hash and submission context. Review verdict/confidence, observed behavior, network indicators, process/file activity and IOCs. Separate static metadata from detonation behavior. Consider sandbox evasion, environment differences, unsupported sample types and inconclusive verdicts. Correlate with Secure Access and endpoint/network telemetry. Treat IOCs as investigative leads; validate confidence and scope before broad blocking. Do not upload confidential production files externally without authorization.

### AI Guardrails and AI-related inspection
AI Guardrails, AI Semantic Inspection/MCP reporting and Cisco AI Defense are related but not interchangeable. Verify supported AI application/path, documented HTTPS inspection prerequisite, direction (prompt/request, response or both), user/group/destination scope, Security/Privacy/Safety control, Monitor/Block action, file-control support and correct report.

For MCP semantic inspection, investigate documented tool/request/response context and report categories. Prompt injection, tool poisoning and tool shadowing explain risks, but do not assume every AI Guardrails policy detects or blocks every MCP threat. Validate current product coverage and tenant behavior.

### Remote Browser Isolation
For missing isolation, verify destination/user match, isolate action, rule precedence, traffic steering and destination support. Distinguish isolated rendering from normal proxy access. Investigate upload/download restrictions separately. Correlate isolation decisions with internet-access events. For unexpected isolation, inspect broad category/destination rules and keep exceptions narrow.

### Endpoint security and posture
Verify agent/client health, registration and supported version; device identity and user association; last check-in and signal freshness; exact posture requirement and reported value. Distinguish missing telemetry from failed posture (stale/unavailable is not healthy). Confirm the access policy consumes the posture signal and uses the correct scope. Re-evaluate after remediation. Do not assume integration blocks every app or path.

## 4. ABC Corp cross-feature scenarios

ABC Corp is illustrative: Delhi and Mumbai branches, remote Windows users, hybrid AD/Entra ID, HR app at 10.10.10.50:443, branch IPsec, Resource Connectors for private access and SWG for internet traffic. These are assumptions, not tenant evidence.

1. **Sensitive HR upload, no DLP event:** capture user/device/URL/direction/time; verify SWG/DLP path, TLS, app coverage, file parsing/encryption, synthetic identifier match, rule scope/order/action and report correlation with SaaS logs. Test matching and non-matching files. Do not assume DLP is broken before checking path and eligibility.
2. **Malware verdict but file reached endpoint:** identify verdict type and inline/asynchronous workflow; compare download/verdict timestamps; verify protocol eligibility, configured action and actual block event; correlate endpoint telemetry. Do not claim retroactive prevention without evidence.
3. **Sensitive AI prompt allowed:** confirm AI app, request path, HTTPS prerequisite, app support, group/destination scope, rule precedence and privacy/DLP action. Inspect correct AI Guardrails event. Test synthetic data; check response direction separately.
4. **Unmanaged endpoint reaches private HR:** identify client ZTA/browser-based/VPN path; verify identity and HR group separately from posture; confirm policy requires expected posture; check broad rules/alternate routes; correlate identity, posture, private-access and application events.
5. **Mumbai misses RBI/SWG control:** compare with Delhi; verify tunnel and actual route/PAC/proxy, DNS, split-tunnel/bypass, direct egress, destination classification, rule order, TLS inspection and certificate trust. Correlate Secure Access, firewall, DNS and endpoint logs.

## 5. Decision tree

```mermaid
flowchart TD
 A[Security-control incident] --> B{Expected Secure Access path?}
 B -- No --> C[Check tunnel, PAC, DNS, routing, bypass and client]
 C --> B
 B -- Yes --> D{Event/report present?}
 D -- No --> E[Check time window, ingestion, filters, coverage and telemetry]
 D -- Yes --> F{Intended rule matched?}
 F -- No --> G[Check identity, groups, scope, destination and rule order]
 F -- Yes --> H{Content or device signal inspectable?}
 H -- No --> I[Check TLS, protocol, file type, encryption, limits and freshness]
 H -- Yes --> J{Intended action enforced?}
 J -- No --> K[Check Monitor vs Block, verdict timing and enforcement evidence]
 J -- Yes --> L[Correlate, preserve evidence and validate]
 E --> G
 G --> H
 I --> J
 K --> L
```

## 6. Production checklist
- [ ] Confirm incident scope and reproduce safely.
- [ ] Normalize timestamps and identify exact transaction.
- [ ] Confirm identity, groups, device identity and signal freshness.
- [ ] Confirm traffic steering and expected enforcement path.
- [ ] Identify actual matched policy/rule and precedence.
- [ ] Validate inspection prerequisites and content eligibility.
- [ ] Distinguish detection/verdict from policy action and enforcement.
- [ ] Correlate reports with IdP, endpoint, network and application logs.
- [ ] Preserve sanitized evidence and document uncertainty.
- [ ] Apply the narrowest approved remediation with rollback.
- [ ] Test positive, negative and bypass cases.
- [ ] Confirm telemetry and document residual risk.

## 7. Knowledge check

| Question | Expected reasoning |
|---|---|
| No DLP event: first check? | Confirm expected DLP path; then coverage, visibility, policy and telemetry. |
| Extension says PDF but parser rejects it? | Compare magic bytes/signature and structure. |
| DLP event says Monitor: was data blocked? | No; Monitor records/detects, not prevention. |
| Malware verdict arrived after download? | Check documented timing and correlate transaction/verdict timestamps. |
| MCP report exists but no AI Guardrails event? | Distinct workflows; verify AI Guardrails scope, direction, prerequisites and action. |
| Device authenticated but posture failed? | Authentication proves identity, not compliance or resource authorization. |
| No dashboard event? | Check path, report scope, timezone, filters, ingestion and retention. |
| Mumbai bypasses RBI? | Compare steering, routing, DNS, PAC/tunnel and rule evaluation. |

## 8. Completion boundary
This module connects DLP, file inspection, cloud malware protection, Secure Malware Analytics, AI Guardrails, RBI and endpoint posture into one troubleshooting method. Completion means concepts, workflows and scenarios were studied; it does not imply live deployment, configuration exercise or tenant verification.

## References
- [Cisco Secure Access Help Center](https://securitydocs.cisco.com/secure-access-sub-landing-page)
- [Cisco Secure Access Help](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp.html)
- [Manage the Data Loss Prevention Policy](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/data-loss-prevention-intro/manage-data-protection-policies.html)
- [Manage Cloud Malware Protection](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/cloud-malware-protection-intro/manage_cloud_malware_protection.html)
- [About Isolated Destinations](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/internet-access-rules-intro/about_isolated_destinations.html)
- [Manage Zero Trust Access Posture Profiles](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/zero-trust-access-intro/manage_zero_trust_access_posture_profiles.html)
- [AI Semantic Inspection Report](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/ai-related-reports-intro/get-started-with-mcp-semantic-agent.html)

Re-check current documentation, release notes, entitlements and tenant-specific behavior before implementation.
