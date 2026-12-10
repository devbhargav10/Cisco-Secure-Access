# Phase 7 — Advanced Security: Cross-Module Integration

**Purpose:** connect the eight modules into one defensible security architecture. This is a conceptual learning reference, not a claim that every engine is invoked for every transaction or that any control has been deployed in a tenant.

## 1. The control questions are different

A secure design does not treat every security feature as one generic scanner. Each control answers a different question and may operate on a different path, object, time and enforcement point.

| Control | Primary question | Typical inspection object / context | Important boundary |
|---|---|---|---|
| DLP (Module 1) | Is sensitive information being exposed or moved contrary to policy? | Content, identifiers, classification, user, destination and activity | Detection/classification does not itself prove a block; Real Time, SaaS API, AI and Email workflows have different coverage |
| File inspection (Module 2) | What is this file and can its structure/content be inspected? | File signature, parser output, text, macros, embedded objects and archive members | A recognized or parsed file is not automatically malware-scanned or fully inspected |
| Cloud Malware Protection (Module 3) | Are supported objects in connected cloud applications malicious or suspicious? | Stored/new/updated cloud objects through authorized platform integrations | Coverage depends on supported application, permissions, scan workflow, limits and remediation support |
| Secure Malware Analytics (Module 4) | What behavior does a suspicious sample exhibit in controlled analysis? | Submitted file/URL, sandbox behavior, report, verdict and indicators | Submission, detonation, verdict and enforcement are separate events |
| AI Guardrails (Module 5) | Does supported AI prompt/response activity violate security, privacy or safety policy? | Supported AI application interactions, direction and eligible uploaded files | Application/direction support and HTTPS inspection matter; this is distinct from MCP Semantic Inspection |
| Remote Browser Isolation (Module 6) | Can risky browsing execute away from the local endpoint? | Browser session for a matching destination | Isolation is not a substitute for DLP, malware controls or transfer-channel validation |
| Endpoint security integration (Module 7) | What device context should influence access? | Device identity, posture/security attributes and signal freshness | Authentication, posture and resource authorization remain separate decisions |
| Advanced troubleshooting (Module 8) | Where did the end-to-end decision fail, and what evidence proves it? | Identity, path, policy, inspection, verdict, enforcement and telemetry | Missing telemetry is not proof that no traffic or inspection occurred |

## 2. Shared architecture: request path and cloud-data path

The following is a logical model. It deliberately shows separate inline and API-based paths. Not every feature is in series with every other feature.

```mermaid
flowchart TB
  subgraph UserPath["User / endpoint initiated path"]
    U[User and endpoint] --> ID[Identity and device context]
    ID --> ST[Traffic steering: client, tunnel, proxy or supported path]
    ST --> POL[Access / Internet policy selection]
    POL --> TLS[Eligible TLS decryption and content visibility]
    TLS --> FILE[File identification and content extraction]
    FILE --> DLP[Applicable DLP / AI Guardrails evaluation]
    FILE --> MAL[Applicable malware reputation / inspection]
    POL --> RBI{Isolate action matched?}
    RBI -->|Yes| ISO[Remote Browser Isolation session]
    RBI -->|No| WEB[Normal permitted web path]
    DLP --> DEC[Configured decision and enforcement]
    MAL --> DEC
    ISO --> DEC
    WEB --> DEST[Destination application]
    DEC --> DEST
  end
  subgraph CloudPath["Connected SaaS / stored-content path"]
    SAAS[Connected SaaS tenant] --> AUTH[Authorized API integration]
    AUTH --> DISC[Discovery / supported change or scan workflow]
    DISC --> APIINSPECT[Applicable DLP and/or cloud malware inspection]
    APIINSPECT --> REM[Supported alert or remediation]
  end
  subgraph Analysis["Deeper malware investigation"]
    SAMPLE[Eligible suspicious sample] --> SUB[Submission to Secure Malware Analytics]
    SUB --> DET[Sandbox detonation where performed]
    DET --> REPORT[Behavior, verdict and indicators]
    REPORT --> IR[Incident investigation and approved response]
  end
  ID -. identity/device context .-> POL
  DEC --> LOG[Events, reports and correlated evidence]
  REM --> LOG
  REPORT --> LOG
  IR --> LOG
```

**Interpretation**
- Identity and posture provide context; they do not replace resource authorization.
- Traffic steering determines whether a request reaches the intended enforcement path.
- File identification/extraction is an eligibility and visibility layer. DLP and malware analysis then answer different questions about eligible content.
- RBI is a destination/session handling decision, not a universal content-inspection engine.
- SaaS API scanning is a separate integration path; it should not be drawn as if every stored object traverses the user's SWG proxy.
- Secure Malware Analytics is a deeper analysis workflow for eligible submitted samples. A report does not automatically mean the original transaction was blocked.
- Events and reports are evidence sources; correlate them with endpoint, identity, SaaS and application logs.

## 3. Relationship map: what complements what

### DLP + file inspection
File inspection helps determine the actual file type and extract readable content. DLP evaluates whether supported extracted content matches sensitive-data identifiers/classifications and whether the configured action applies. If the file is encrypted, unsupported or only partially extracted, DLP cannot be assumed to have seen the hidden content. TLS decryption and file-level decryption are different boundaries.

### File inspection + malware protection + Secure Malware Analytics
File inspection identifies/parses eligible content. Malware protection may use reputation and antivirus/static checks; eligible unknown samples may be submitted for deeper analysis. Secure Malware Analytics provides behavioral evidence when a sample is actually detonated. Do not collapse these into a guarantee that every file is sandboxed or that every verdict is synchronous.

### DLP + AI Guardrails + MCP Semantic Inspection
AI Guardrails is a DLP-policy workflow for supported AI application prompt/response interactions and eligible file content. MCP Semantic Inspection is a separate Internet Access security-profile capability for supported MCP requests to public MCP servers. They have different policy locations, prerequisites, coverage and reports. Do not infer an MCP report from an AI Guardrails event or vice versa. Cisco AI Defense is a separate broader product, not another name for either Secure Access feature.

### SWG + RBI + DLP + malware controls
SWG policy governs eligible web traffic. RBI isolates matching browser sessions. DLP may inspect eligible supported transfers/content on its own path, and malware controls evaluate eligible files. An isolated browser does not prove an upload was blocked; a DLP event does not prove malware analysis ran.

### Endpoint posture + identity + private access
Identity answers who the user is. Endpoint posture contributes device context. The private-resource policy decides whether the identity/device context is authorized for that resource. A user may authenticate and still be denied; a healthy device may still lack HR group membership; missing or stale posture must not silently be treated as compliant.

## 4. ABC Corp control mapping

ABC Corp is the illustrative 300-employee environment used throughout the course: Delhi and Mumbai offices, 100 remote Windows users, AD and Entra ID, and a private HR application at `10.10.10.50:443` restricted to the HR group. Branch connectivity uses IPsec; private HR access uses the established private-access/Resource Connector design; eligible internet traffic uses SWG.

| Scenario | Controls that matter | Validation evidence |
|---|---|---|
| HR user uploads a synthetic payroll file to a supported SaaS destination | Steering, identity/group, applicable DLP path, file parsing, rule action | User/device, destination/activity, identifier/classification, matched rule, event and actual transfer outcome |
| User downloads an unfamiliar attachment | Steering, file inspection, reputation/AV, eligible malware analysis, endpoint response | File hash/type, scan eligibility, verdict timestamp, policy action, endpoint receipt and event correlation |
| Finance user submits confidential data to a supported AI app | Identity, supported AI app/direction, HTTPS inspection, AI Guardrails classification and action | Prompt/response direction, supported coverage, classification, rule, event and actual application result |
| Remote user visits a risky unknown website | Remote traffic steering, destination classification, Internet Access rule, RBI isolate action | Matched destination/rule, isolation/session evidence, normal-vs-isolated test |
| Remote user with disabled firewall requests private HR | Endpoint identity/posture, HR group authorization, private-access rule and connector path | Fresh posture result, identity/group, matched rule, posture/private-access events and app reachability |
| No security event appears after a reported action | Path coverage, integration health, report filters/timezone/retention, endpoint and SaaS logs | Reproduction timestamp, path evidence, event IDs and independent source logs |

All scenarios are proposed validation designs, not tenant configurations or claims of successful enforcement.

## 5. Investigation order for a multi-control incident

Use this order to avoid changing the wrong policy layer:

1. **Identify the transaction:** user, device, application, destination, action, file/prompt and exact timestamp/timezone.
2. **Prove the path:** branch tunnel, remote client, SWG/proxy, private access, isolated browser, direct ISP or SaaS API integration.
3. **Establish identity and device context:** authenticated principal, effective groups, device association, posture result and signal freshness.
4. **Find the effective policy:** rule scope, order, exclusions, action, identity, destination, application and direction.
5. **Confirm inspection eligibility:** supported app/protocol/file type, TLS visibility, API permissions, size/nesting/encryption and feature limits.
6. **Separate detection from decision:** identifier/classification, malware reputation, sandbox verdict, AI classification or posture result.
7. **Prove enforcement:** block/monitor/isolate/remediation action and whether the application/endpoint transaction actually changed.
8. **Correlate telemetry:** Secure Access event/report with IdP, endpoint, SaaS and application evidence.
9. **Remediate narrowly:** change the smallest approved control, preserve evidence and test both positive and negative cases.

### Evidence-state vocabulary

| State | Meaning |
|---|---|
| Not in path | Traffic/data did not traverse the relevant enforcement or integration path |
| Not eligible | Feature/path was reached, but application/content/protocol or limits excluded the object |
| Not visible | Required content was encrypted, unsupported, malformed or not extractable |
| Inspected, no match | Inspection occurred but the detector/classification did not match |
| Match, monitor | A violation/verdict was recorded without preventive enforcement |
| Match, blocked | The enforcement point prevented the supported transaction; verify with outcome evidence |
| Delayed verdict | Analysis completed after the initial transaction; do not backdate prevention |
| Telemetry unavailable | Evidence is missing or delayed; investigate collection, filtering and retention before drawing conclusions |

## 6. Production design principles

- Define coverage by **channel and activity**, not just by product name: web upload, cloud-stored object, AI prompt, email and endpoint transfer are different paths.
- Maintain an explicit unsupported/uninspectable-content policy. Never label uninspected content as clean.
- Start with monitor mode where appropriate, tune using synthetic and approved test data, then phase in block actions.
- Use least-privilege groups and narrow exceptions. Review overlapping group membership and broad rules.
- Keep endpoint posture freshness and missing-signal behavior explicit.
- Test user experience and business compatibility for RBI.
- Treat sandbox and AI classifications as evidence with scope/confidence, not universal truth.
- Define event ownership, timestamps/timezones, retention and correlation identifiers.
- Record product version, package/license, documentation review date and tenant-specific validation for implementation runbooks.
- Never upload confidential samples to external analysis services without organizational authorization.

## 7. Revision checks

1. DLP classification match means sensitive content was identified; it does not prove the action was blocked.
2. A malware verdict and a DLP verdict answer different questions.
3. A sandbox submission is not proof of detonation, and detonation is not proof of enforcement.
4. AI Guardrails and MCP Semantic Inspection are separate Secure Access capabilities with different scopes.
5. RBI isolates eligible browser sessions; it does not automatically govern every transfer channel.
6. Endpoint posture is a device signal, not the user's identity or the resource authorization decision.
7. A missing event is an evidence gap until path, filters, ingestion and retention are checked.

## 8. Cisco documentation starting points

- [Cisco Secure Access Help Center](https://securitydocs.cisco.com/secure-access-sub-landing-page)
- [Manage the Data Loss Prevention Policy](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/data-loss-prevention-intro/manage-data-protection-policies.html)
- [Built-in Data Identifiers](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/built-in-data-identifiers-intro/built-in_data_identifiers.html)
- [Manage File Inspection and File Analysis](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/file-inspection-intro/manage-file-inspection-and-file-analysis.html)
- [Manage Cloud Malware Protection](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/cloud-malware-protection-intro/manage_cloud_malware_protection.html)
- [About Isolated Destinations](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/internet-access-rules-intro/about_isolated_destinations.html)
- [Manage Zero Trust Access Posture Profiles](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/zero-trust-access-intro/manage_zero_trust_access_posture_profiles.html)
- [AI Semantic Inspection Report](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/ai-related-reports-intro/get-started-with-mcp-semantic-agent.html)

Product behavior, feature availability, limits and UI labels change. Check the live Cisco Help page, release notes, package entitlement and tenant settings before implementation.
