# Module 1 — Data Loss Prevention (DLP)

**Learning completed — 1 December 2026.**

DLP identifies and controls sensitive information movement/exposure; it is not simply malware detection.

## Identification
Pattern/regex matching, keywords/dictionaries, document fingerprinting where supported, classification/file labels and content inspection. File extension alone does not prove content type.

## Actions and rollout
Depending on feature/rule: allow, monitor, warn or block. Detection is not the same as enforcement. Start in monitor mode, tune false positives, test positive and negative cases, then enforce gradually.

## Real-time DLP
Inspects eligible traffic on the applicable inline/web-proxy or supported transfer path. In the lesson we noted HTTPS inspection must be enabled for the relevant identity in the applicable web access policy for Real Time DLP to inspect relevant HTTPS traffic. Verify current product guidance.

## SaaS API DLP and discovery
An authorised cloud-tenant API integration can inspect supported stored content/context, subject to platform support, permissions, rate limits and remediation support. Discovery scans can identify existing files matching configured classifications. Cisco guidance consulted in the lesson recommended allowing about 24 hours after tenant authorisation for user enumeration; API rate limits affect throughput. Re-check current guidance.

## Rule scope
One DLP policy can contain multiple rules; separate policies per department are not inherently required. Rules may scope identities, destinations/platforms, classifications/labels, file types/size, resources/exposure and actions. Exact fields vary by mode.

Upload and external sharing are different activities: allowing upload does not prove later external sharing is controlled. Folder permission changes do not necessarily trigger rescanning of every file inside.

## File handling
Supported archives may be extracted and inspected. Password-protected/encrypted content may not be inspectable if decryption is unsupported. Malware sandboxing is different from DLP and does not automatically decrypt files or classify sensitive business data. Validate format, size/nesting limits and unsupported-content handling.

## Conceptual paths

```mermaid
flowchart TB
 subgraph Inline[Real-time path]
  U[User action] --> ST[Traffic steering]
  ST --> I[Secure Access inspection]
  I --> D[DLP classification and rule]
  D -->|Allow / monitor| DEST[Destination]
  D -->|Block / warn| ACT[Enforcement]
 end
 subgraph API[SaaS API path]
  CLOUD[Connected SaaS tenant] --> API[Authorised API integration]
  API --> SCAN[Inspect supported stored content]
  SCAN --> RULE[DLP rule evaluation]
  RULE --> REM[Supported remediation / event]
 end
```

## Troubleshooting
1. Confirm real-time vs SaaS API coverage.
2. Check identity, app, resource, file type and activity scope.
3. Verify TLS inspection/API authorisation and permissions.
4. Check classification, fingerprint, keyword or label match.
5. Confirm rule action: monitor/allow/warn/block.
6. Verify enforcement and correct report/API event.
7. Check encryption, unsupported formats, size limits, API limits and scan timing.

## Mobile and adjacent controls
A personal mobile may use a direct ISP path and bypass corporate inspection even if the user authenticates with a corporate identity. Identity is not device identity/posture. Consider managed status, OS version, encryption, firewall, endpoint protection and MDM compliance.

SWG governs eligible web traffic; CASB provides cloud-app visibility/control; DLP protects sensitive content; malware protection evaluates maliciousness.

## Current Cisco product scope and operational limits

Cisco's current DLP policy documentation describes several distinct workflows; do not describe DLP as a single inline proxy feature:

- **Real Time DLP:** rules for eligible web-proxy traffic and supported file transfers to external devices (for example USB/Bluetooth storage, network shares and local/network printers).
- **SaaS API DLP:** scans supported content in authorized cloud applications; API permissions, vendor rate limits, supported file types and remediation capabilities determine coverage.
- **AI Guardrails:** inspects supported prompt/response interactions with supported AI applications under the DLP policy.
- **Email DLP:** enhances outgoing-email protection in conjunction with Cisco Secure Email Threat Defense.
- **Discovery Scans:** identify existing files in supported cloud applications that match selected classifications; this is different from inline enforcement.

**Limits documented in Cisco Help (check again before production use):** plain-text scanning up to 50 MB; archives and embedded files can be extracted up to 100 files nested up to 10 levels; documented SaaS API rate limits are vendor-SLA dependent (typically up to 10 requests/second for Microsoft 365 and 20 requests/second for Google Drive); Discovery Scan guidance describes up to 36,000 files/hour and 864,000 files/day at an average 1 MB file size. Discovery and incremental scans share rate limits. Cisco advises waiting approximately 24 hours after tenant authorization before initiating a Discovery Scan so user enumeration can complete. These are documented service limits, not throughput guarantees for every tenant or file mix.

Real Time DLP also supports scanning outbound traffic isolated by Remote Browser Isolation. For supported streamed AI responses, a DLP BLOCK verdict can terminate the SWG stream and redirect the user, but Cisco warns that this does **not** guarantee every part of the streamed response was withheld. Treat this as a residual-exposure limitation in risk assessment and testing.

### Updated rule-evaluation model

```mermaid
flowchart TD
 A[Identify DLP use case] --> B{Where is the data?}
 B -->|Web / supported external transfer| C[Real Time DLP]
 B -->|Stored in connected SaaS| D[SaaS API DLP / Discovery]
 B -->|AI prompt or response| E[AI Guardrails]
 B -->|Outgoing email| F[Email DLP with Secure Email Threat Defense]
 C --> G[Check traffic path, supported activity and HTTPS inspection]
 D --> H[Check tenant authorization, API scopes, rate limits and scan coverage]
 E --> I[Check supported app, direction, HTTPS and file criteria]
 F --> J[Check mail integration and supported workflow]
 G --> K[Evaluate classification, rule and action]
 H --> K
 I --> K
 J --> K
 K --> L[Verify event, enforcement or remediation outcome]
```

## Sources
- [Manage the Data Loss Prevention Policy — Cisco Secure Access Help](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/data-loss-prevention-intro/manage-data-protection-policies.html) — updated 7 December 2026; source for DLP rule families, coverage and limits.
- [Cisco Secure Access documentation changes — 30 November 2026](https://www.cisco.com/c/en/us/td/docs/security/secure-access/changelog/cisco-secure-access-documentation-changes/g_november-2026/securitydocs-changes-2026-11-30.html) — source for recent DLP documentation changes.
- [Cisco Secure Access Help Center](https://securitydocs.cisco.com/secure-access-sub-landing-page) — use for current feature-specific configuration pages.


## Identifier tuning, exclusions and reporting caveats

- Cisco's built-in data identifiers can use pattern matching, Bloom filters, dictionaries with proximity terms and machine-learning identifiers for selected unstructured data categories. Built-in identifiers are added to a Data Classification, and the classification is then selected in a DLP rule.
- A custom identifier can use terms and regular expressions, plus threshold/unique-threshold and proximity qualifiers. A higher threshold can reduce false positives by requiring more occurrences.
- Cisco's Built-in Data Identifiers documentation (updated 23 November 2026) describes custom-identifier proximity within 20 terms; the DLP policy best-practices page also describes a 10-term example. Treat proximity distance as identifier/workflow-specific and check the current page/UI rather than assuming one universal value.
- **Exclusions override inclusions** in a Real Time DLP rule. When the same destination is both included and excluded, the exclusion takes precedence.
- Chunked/multipart uploads can prevent full-file inspection in some applications. The report's inspected-byte count may represent a chunk rather than the full original file; check the file-size rule semantics and proxy metadata.
- For file-size-only rules with Monitor action, Cisco intentionally does not log uploads for certain MIME types; Block action logs uploads regardless of MIME type. Do not mistake this documented logging behavior for a missing DLP engine.
- Machine-learning identifiers for unstructured content apply to supported DLP file types and do not apply to form data. Check the supported file/form type list and OCR settings for each workflow.

## Architecture diagrams

### Real-time, SaaS API, AI Guardrails and Email DLP coverage
```mermaid
flowchart TD
 A[Identify data-protection use case] --> B{Where is the activity?}
 B -->|Eligible web or supported transfer| C[Real Time DLP]
 B -->|Connected cloud tenant| D[SaaS API DLP / Discovery]
 B -->|AI application prompt or response| E[AI Guardrails]
 B -->|Outgoing email| F[Email DLP with Secure Email Threat Defense]
 C --> G[Traffic path, identity and HTTPS prerequisites]
 D --> H[OAuth/API authorization, scope and rate limits]
 E --> I[Supported app, direction, identity and file criteria]
 F --> J[Email integration and supported message/attachment coverage]
 G --> K[Classification and rule evaluation]
 H --> K
 I --> K
 J --> K
 K --> L[Monitor / Block / supported remediation]
 L --> M[Verify event and actual enforcement]
```

### DLP decision sequence
```mermaid
sequenceDiagram
 participant U as User or cloud application
 participant P as Proxy / supported API integration
 participant D as DLP engine
 participant R as DLP rule
 participant E as Event/report
 U->>P: Upload, share, store or submit content
 P->>D: Send eligible content and context
 D->>D: Identify and classify supported content
 D->>R: Evaluate scope, criteria and action
 alt Monitor
  R-->>P: Record violation without block
 else Block
  R-->>P: Apply configured block where supported
 end
 P->>E: Record event and enforcement result
```
