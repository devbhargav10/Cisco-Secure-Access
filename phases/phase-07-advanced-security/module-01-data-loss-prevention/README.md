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

## Sources
Cisco Secure Access Help Center — DLP overview, policy management, Real Time DLP rules, SaaS API DLP/rules: https://docs.sse.cisco.com/  
Cisco DevNet — DLP Rule Events API: https://developer.cisco.com/  
Lesson research consulted Cisco pages updated around 23 Nov 2026. Portal links are used rather than unverified deep article URLs.