# Module 5 — AI Guardrails troubleshooting playbook

## First principle: prove the inspection path
```mermaid
flowchart TD
 A[AI interaction not protected as expected] --> B{Traffic reaches Secure Access?}
 B -->|No| C[Check PAC, tunnel, routing, local breakout and bypass]
 B -->|Yes| D{Supported AI application and direction?}
 D -->|No| E[Confirm app support and Prompt / Response limitation]
 D -->|Yes| F{HTTPS inspection applies to same identity?}
 F -->|No| G[Align Access policy, identity and decryption]
 F -->|Yes| H{Rule scope and classification match?}
 H -->|No| I[Check users, groups, destination, direction, classification and files]
 H -->|Yes| J{Configured action?}
 J -->|Monitor| K[Event is logged; prompt may continue]
 J -->|Block| L[Verify enforcement, exceptions and event evidence]
```

## Prompt is not inspected
1. Confirm traffic steering and Secure Access activity record.
2. Confirm destination is a supported AI application.
3. Confirm Prompt direction is selected.
4. Verify HTTPS inspection for the same identity in the applicable Access policy.
5. Check identity/group membership, destination scope, exclusions and rule enablement.

## Response is not inspected
1. Confirm Response or Prompt & Response is selected.
2. Verify that the AI application supports response inspection.
3. Remember Microsoft Copilot is currently Prompt-only in Cisco's 7 December 2026 rule guide.
4. Check whether the response traverses the supported inspection path and whether HTTPS inspection applies.

## Uploaded file is not detected
1. Confirm the file was uploaded in the prompt interaction covered by the rule.
2. Check whether the rule uses Data Classifications or File Labels.
3. Validate selected file-label criterion and supported file extension list.
4. Check encryption, password protection, format, size and extraction/parser support.
5. Confirm the user, destination and rule are in scope.

## Violation recorded but action was not blocked
1. Check whether action is Monitor rather than Block.
2. Confirm rule is enabled and correctly scoped.
3. Inspect exceptions, precedence and any bypass path.
4. Correlate violation event with enforcement outcome and user experience.

## False positive / legitimate prompt blocked
1. Identify the matched classification and severity.
2. Use synthetic test cases to reproduce without exposing sensitive payloads.
3. Check whether prompt context or file extraction caused the match.
4. Narrow identity, application, direction or classification scope.
5. Use Monitor while tuning; document exception owner and expiry.
6. Re-test before returning to Block.

## Minimum evidence checklist
- Timestamp and timezone.
- User identity and effective group membership.
- Device and traffic steering method.
- AI application/destination and Prompt/Response direction.
- HTTPS inspection state and Access policy match.
- AI Guardrails rule, classification, severity and action.
- Event ID, violation type, notification and actual enforcement outcome.
- File type/label and safe metadata only; do not paste confidential prompt contents into tickets.

## Safe validation
Use synthetic PII-like values, harmless prompt-injection test strings and benign documents. Never test with real credentials, employee records, customer information or proprietary code in a public AI service.


## MCP traffic is not visible in AI Semantic Inspection
1. Confirm the activity is MCP traffic and identify the MCP server endpoint.
2. Verify the MCP server is publicly hosted on the internet; current Cisco documentation describes this scope and request inspection, not universal private-server or response coverage.
3. Prove the flow reaches Secure Access through a supported path (for example Remote Access VPN, SD-WAN, IPsec/CNHE or another documented ZTA/web-forwarding path).
4. Check the applicable Internet Access security profile has Decryption and AI Semantic Inspection enabled.
5. Confirm an Internet Access allow rule applies that profile to the traffic.
6. Review Monitor > AI Semantic Inspection and Activity Search; correlate the MCP server URL, message type, verdict and event details.
7. Do not expect a separate Monitored verdict in the current report; current summaries distinguish Allowed and Blocked messages.

Threat categories to recognise: Data Exfiltration, Prompt Injection, Tool Poisoning and Tool Shadowing.
