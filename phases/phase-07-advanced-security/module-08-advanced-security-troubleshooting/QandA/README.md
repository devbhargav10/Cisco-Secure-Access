# Module 8 — Advanced Security Troubleshooting Q&A

These answers test investigation logic. Verify product behavior against current documentation and the tenant.

1. **DLP did not block an upload. First move?** Capture user/device/destination/direction/time; confirm the DLP path; then check visibility, supported content, detector, policy scope/order and action. Missing event is not automatically an engine failure.
2. **Not inspected vs no match vs monitored vs blocked?** Not inspected means outside coverage/content unavailable; no match means inspected but detector did not match; monitored means recorded/alerted without prevention; blocked means enforcement prevented the transaction with event evidence.
3. **Why is an encrypted ZIP difficult?** Inner files may be inaccessible without supported decryption/password handling. This is a visibility limitation, not a clean verdict.
4. **Why can a PDF extension identify as another type?** Extensions are user-controlled. Validate magic bytes/signature and structure.
5. **Malware verdict exists but download reached endpoint: enforcement failure?** Not necessarily. Check inline/asynchronous workflow, transaction eligibility, configured action and download/verdict timestamps; correlate endpoint evidence.
6. **Static vs dynamic malware analysis?** Static inspects sample characteristics without execution; dynamic executes in a controlled environment and observes behavior. Both have limits, including evasion and environment differences.
7. **Why not block every sandbox IOC globally?** Validate confidence, context, prevalence, scope and business impact before proportionate enforcement.
8. **MCP report exists but no AI Guardrails event?** They are distinct inspection/reporting paths. Verify app, traffic path, direction, prerequisites, rule scope and correct report independently.
9. **Why can HTTPS inspection matter to AI Guardrails?** Documented workflows may require inspection of encrypted app traffic to evaluate prompts/responses/files. Verify exact prerequisites and supported app/path.
10. **Prompt monitored but not blocked?** Confirm matched rule/action. Monitor records; Block prevents where supported. Check Security/Privacy/Safety control, direction, app and group/destination scope.
11. **Expected RBI destination opens normally?** Check destination match, isolate action, rule order, user scope and steering; correlate isolation and internet-access events.
12. **Device authenticates but fails posture?** Authentication establishes identity, posture evaluates device state and authorization decides resource access. Verify policy consumption and signal freshness.
13. **No dashboard event means no traffic?** No. Check path coverage, timezone, filters, ingestion, retention and event type; correlate endpoint, DNS, firewall, identity and app logs.
14. **Safest custom DLP test?** Synthetic values in approved workflow; test matches and near-misses, regex boundaries, proximity, thresholds and file types.
15. **Defensible troubleshooting evidence?** Timestamped reproduction, identity/device context, path, matched rule, inspection eligibility, verdict/action, event IDs, corroborating logs, approved remediation and positive/negative retest. Label confidence.

## ABC Corp scenario — sensitive HR upload
An HR employee at home uploads a synthetic file containing a test identifier to an approved SaaS destination. No DLP block occurs. Check remote SWG/DLP path, TLS/app coverage, file parsing/encryption, identifier, rule scope/order and Monitor/Block. Correlate reports with SaaS logs and test matching/non-matching files. Do not create a broad rule before identifying the failure layer.

## ABC Corp scenario — unmanaged endpoint
A user authenticates and reaches private HR from an unmanaged device. Identify client ZTA/browser-based/VPN path; check identity and HR group separately from posture; verify posture requirements, broad rules/alternate routes and correlate posture/private-access/app events. Authentication alone is not proof of trust.
