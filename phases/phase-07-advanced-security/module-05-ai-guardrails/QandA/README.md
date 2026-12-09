# Module 5 — AI Guardrails: Questions and answer guide

**Study completed: 8 December 2026.**

## Questions
1. Why are AI Guardrails required in addition to ordinary SWG and DLP?
2. Explain Security, Privacy and Safety guardrails with one example each.
3. What is prompt injection? How is it different from a jailbreak?
4. What is the difference between Prompt and Response inspection?
5. Why is HTTPS inspection a prerequisite?
6. What must align between the AI Guardrails rule and Access policy?
7. Where do you configure an AI Guardrails rule?
8. Can Data Classifications and File Labels both be selected in one rule?
9. What is the current Microsoft Copilot inspection-direction limitation?
10. How can uploaded files in prompts be covered?
11. What is the difference between Monitor and Block?
12. A violation event exists but the user completed the prompt. What do you check?
13. An AI response is not inspected. What are the likely causes?
14. Distinguish Secure Access AI Guardrails, AI Semantic Inspection for MCP and Cisco AI Defense.
15. What is tool poisoning?
16. How would you deploy guardrails for Engineering, HR and Finance?
17. What evidence is required to troubleshoot a false positive?

## Answer guide
1. SWG governs eligible web access and conventional DLP protects sensitive information; AI Guardrails adds AI-aware prompt/response classifications for security, privacy and safety risks.
2. Security: prompt injection; Privacy: personal/account information; Safety: harmful or abusive content.
3. Prompt injection manipulates model instructions; jailbreak attempts bypass safety/policy restrictions. They can overlap.
4. Prompt is user/system-to-AI; Response is AI-to-user/system. Coverage is application- and direction-dependent.
5. HTTPS encrypts application payloads. The service must inspect eligible traffic after authorised decryption.
6. The identity and relevant traffic scope must be covered by an Access policy rule with HTTPS inspection enabled, as required by Cisco's rule guide.
7. Secure → Policy → Data Loss Prevention Policy → Add Rule → AI Guardrails Rule.
8. Yes. A rule can combine Data Classifications with specific File Labels, or combine Data Classifications with the no-label condition. However, specific File Labels and the no-label condition are mutually exclusive. File Size and File Type are additional file filters. Check the current rule guide for the exact interaction of criteria.
9. Microsoft Copilot is currently Prompt-only according to the 7 December 2026 rule documentation.
10. Use supported file controls/classification or file-label criteria and verify file type is supported and extractable.
11. Monitor records matching activity; Block enforces prevention.
12. Check whether action is Monitor, whether rule is enabled, policy precedence, exceptions, enforcement evidence and event semantics.
13. Response direction not selected, app response inspection unsupported, traffic bypass, decryption mismatch, rule scope or application recognition.
14. AI Guardrails apply to supported AI app prompts/responses in the Secure Access DLP policy; AI Semantic Inspection covers supported MCP interactions; AI Defense is a broader AI security product.
15. A malicious or compromised tool/server description or output attempts to manipulate an agent into unsafe behaviour.
16. Pilot with department-specific identity/destination scope; monitor first; validate synthetic positive/negative cases; tune; block only high-confidence violations; retain exceptions and rollback.
17. Timestamp, identity/group, device, destination, direction, steering path, HTTPS inspection status, matched classification, rule/action, event ID and business impact.

## Completion record
The learner confirmed completion of the full Module 5 lesson on 8 December 2026. This is study completion, not proof of tenant configuration or live enforcement testing.
