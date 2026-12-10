# Module 8 — Advanced Security Troubleshooting Playbook

## Triage order
1. Scope: one user/device/app/location or widespread?
2. Transaction: exact timestamp/timezone, URL, direction, file/app and reproduction.
3. Identity: principal, groups, provisioning and session state.
4. Endpoint: agent/client health, device identity, posture and signal freshness.
5. Path: tunnel, client, PAC/proxy, DNS, routing, split tunnel and bypass.
6. Policy: enabled state, scope, precedence, matched rule and action.
7. Inspection: TLS, protocol/app support, content eligibility and limits.
8. Verdict: detector, malware verdict, AI control or isolation decision.
9. Enforcement: Monitor vs Block/Isolate; inline vs delayed verdict.
10. Telemetry: correct report, time window, filters, ingestion and correlated logs.
11. Remediation: smallest approved change, rollback and positive/negative validation.

## Symptom-to-check matrix

| Symptom | First checks | Evidence |
|---|---|---|
| No DLP event | Path, workflow coverage, TLS, supported app/file | Activity/DLP event, SaaS log |
| DLP detects but does not prevent | Matched action, Monitor vs Block, precedence | Rule/action and enforcement result |
| Sensitive file not identified | Identifier, regex, proximity, threshold, parser | Synthetic positive/negative test |
| Encrypted archive passes | Encryption/password and nested-file limits | Inspection outcome and policy handling |
| Malware file downloaded | Inline/asynchronous path, verdict timing, protocol, action | Download/verdict timestamps, endpoint telemetry |
| Sandbox inconclusive | Sample integrity, supported type, evasion, environment | Analysis report and hash |
| AI prompt allowed | AI app/path, direction, HTTPS prerequisite, scope/action | AI Guardrails event and app record |
| MCP report but no DLP event | Distinct feature/report workflows | Correct report and rule evaluation |
| RBI not applied | Destination match, isolate action, precedence, steering | Isolation decision and internet activity |
| Posture denial | Agent health, signal freshness, requirement and scope | Endpoint/posture and access events |
| No dashboard event | Timezone, filters, ingestion, retention and bypass | IdP, DNS, firewall, endpoint and app logs |

## Decision tree

```mermaid
flowchart TD
 A[Incident] --> B{Expected path?}
 B -- No --> C[Fix steering: tunnel, PAC, DNS, route, bypass]
 C --> B
 B -- Yes --> D{Event exists?}
 D -- No --> E[Check telemetry window, filters, ingestion, coverage]
 D -- Yes --> F{Correct rule matched?}
 F -- No --> G[Identity, group, destination, scope, order]
 F -- Yes --> H{Inspection signal/content available?}
 H -- No --> I[TLS, protocol, file limits, encryption, freshness]
 H -- Yes --> J{Expected action enforced?}
 J -- No --> K[Monitor vs Block, verdict timing, enforcement evidence]
 J -- Yes --> L[Correlate, document and validate]
 E --> G
 G --> H
 I --> J
 K --> L
```

## Feature checklists

### DLP
- [ ] Confirm channel and traffic path.
- [ ] Confirm TLS/content visibility and supported application.
- [ ] Check file type, size, archive depth, encryption and extraction.
- [ ] Validate identifier/regex/proximity with synthetic data.
- [ ] Confirm classification, rule scope, precedence and direction.
- [ ] Confirm Monitor/Block and actual event action.

### Malware and file inspection
- [ ] Confirm transaction eligibility and scan workflow.
- [ ] Validate actual file signature, not just extension.
- [ ] Check parsing, nested archives and encryption limits.
- [ ] Separate reputation/static/dynamic verdict evidence.
- [ ] Compare transaction and verdict timestamps.
- [ ] Correlate endpoint evidence and enforcement action.

### AI Guardrails
- [ ] Confirm supported AI application and traffic path.
- [ ] Verify documented HTTPS inspection prerequisite.
- [ ] Check prompt/request versus response direction.
- [ ] Check user/group/destination scope and rule order.
- [ ] Confirm Security/Privacy/Safety control and Monitor/Block.
- [ ] Use correct report; do not conflate MCP semantic inspection with AI Guardrails.

### RBI
- [ ] Verify destination and user match.
- [ ] Confirm isolate action and rule precedence.
- [ ] Check SWG/proxy steering and direct-egress bypass.
- [ ] Correlate isolation decision and internet-access event.
- [ ] Validate download/upload controls separately.

### Endpoint posture
- [ ] Confirm agent/client health and supported version.
- [ ] Confirm device identity and user association.
- [ ] Check signal freshness and exact posture requirement.
- [ ] Confirm access policy consumes the signal.
- [ ] Re-evaluate after remediation and test compliant/untrusted devices.

## ABC Corp quick playbooks
- **Delhi/Mumbai discrepancy:** compare known-good and affected transactions; verify IPsec, route, DNS, PAC/proxy, split tunnel and direct egress; then destination classification, rule match and TLS trust. Tunnel-up does not prove all traffic traverses it.
- **Remote HR access:** verify remote path (client ZTA, browser-based or VPN), identity, HR group, posture, Resource Connector availability and HR app TCP/443 reachability. Authentication does not replace authorization or posture.
- **Sensitive upload with no event:** confirm SWG/DLP path, TLS, app support, file visibility, identifier, action and report filters. Test synthetic data; do not broaden policy before locating the failure layer.

## Escalation packet
Include incident ID, impact, exact time/timezone, reproduction, sanitized user/device/app identifiers, path, policy/rule names, event/report IDs, screenshots/logs, content eligibility, verdict/action, change history and tests. Remove secrets and unnecessary personal data. State what is confirmed versus inferred.

## Change and closure discipline
- Obtain change approval and define rollback before modifying production policy.
- Prefer one narrow change at a time.
- Test a case that should match and a case that should not.
- Verify enforcement and telemetry independently.
- Record residual limitations, owner and follow-up date.
