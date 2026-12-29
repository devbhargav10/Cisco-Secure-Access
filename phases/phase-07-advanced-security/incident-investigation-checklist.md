# Phase 7 — Advanced Security Incident Investigation Checklist

Use this checklist to investigate an advanced-security event across DLP, file inspection, cloud malware protection, Secure Malware Analytics, AI Guardrails, Remote Browser Isolation (RBI), and endpoint-security integrations.

This is a generic investigation workflow, not a tenant-specific runbook. Console labels, available telemetry, retention, policy actions and feature prerequisites vary by product release, license and tenant configuration. Validate each step against current Cisco documentation and an authorized environment.

## 1. Establish the event

Record a minimal, sanitized incident summary before changing policy:

- Incident/ticket ID and investigator.
- Timestamp with timezone and relevant time window.
- User or identity reference, device reference, and network/site context.
- Application, destination, URL or file identifier, as applicable.
- Reported action: upload, download, sharing, browsing, prompt submission, file execution or other activity.
- Expected outcome versus observed outcome.
- Source of the alert or report and its evidence reference.

Avoid copying sensitive content, credentials, full prompts, confidential files or unnecessary personal data into the ticket.

## 2. Identify the control that answers the question

| Investigation question | Candidate control | What it can establish | What it does not establish by itself |
| --- | --- | --- | --- |
| Was sensitive information detected in a supported data movement or sharing context? | DLP | A configured policy/identifier matched in an inspected context and the configured action was applied or reported. | That every channel, app, file type or transfer was inspected; or that malware was absent. |
| Was a file inspected and classified under configured inspection rules? | File inspection / content analysis | Inspection result, supported content and policy outcome for the observed transaction. | That all content was fully inspected or that another security engine completed its analysis. |
| Did cloud malware protection produce a verdict for the inspected object? | Cloud Malware Protection | Verdict and action available in the relevant event/report for that object. | That DLP or endpoint controls evaluated the same object. |
| Is deeper file analysis or detonation evidence available? | Cisco Secure Malware Analytics | Analysis result for the submitted/observed artifact, where integration and evidence exist. | That the artifact was submitted automatically or that the verdict applies to a different file/hash. |
| Did a supported AI application interaction match configured AI Guardrails? | AI Guardrails | A configured rule's detection and policy result in the supported inspection path. | That every AI app, prompt, response or encrypted session was visible. |
| Was the browsing session isolated? | RBI | Session routing/isolation evidence and the applicable policy behavior. | That downloads, uploads, clipboard, DLP or malware controls were automatically covered by the same decision. |
| Did endpoint security report a device or file risk? | Endpoint security integration | The connected endpoint product's reported posture, detection or response state. | That Secure Access independently verified the endpoint's full state or blocked the same network transaction. |

Use the candidate control to guide investigation, not to assume it ran. Confirm the actual traffic path, prerequisites, policy scope and evidence.

## 3. Correlate the evidence

1. Normalize timestamps to one timezone and document any clock skew.
2. Correlate identity, device, destination/application, file hash or transaction reference only when the same value is available in both records.
3. Verify the event belongs to the same session or transaction; nearby timestamps alone are not proof.
4. Check policy version, rule name, scope, action, exception and relevant feature prerequisites.
5. Trace the traffic path: client steering, DNS/proxy/VPN path, connector or private-access path, and TLS inspection state as relevant.
6. Preserve report/export identifiers and the query window so another investigator can reproduce the lookup.

## 4. Investigate a missing or unexpected verdict

Check in order:

- Was the traffic actually routed through the intended inspection path?
- Was the user/device/group in the rule scope at the event time?
- Was the feature licensed, enabled and supported for this app, direction, protocol and content type?
- Were TLS inspection, certificate trust, application identification or other prerequisites satisfied?
- Did a bypass, exception, allow rule, unsupported content or size/inspection limit apply?
- Is the relevant event delayed, filtered, sampled or outside the report's retention window?
- Is the evidence from the same object/session, rather than a similar name or different hash?
- Does the product documentation describe this behavior as prevention, detection, reporting or an integration signal?

Do not infer “control failed” from an absent log until telemetry coverage and retention are understood. Do not infer “safe” from an absent verdict.

## 5. Contain and remediate carefully

- Follow the organization's incident response and change-approval process.
- Prefer a narrowly scoped, reversible policy change with an explicit owner and rollback plan.
- Validate the proposed change with synthetic or approved test data.
- Confirm both the intended block/detect outcome and legitimate traffic behavior.
- Record the before/after policy state, test result, approval and time.
- Escalate suspected product defects with sanitized reproducible evidence and current documentation references.

## 6. Closeout record

A useful closeout should distinguish:

- **Observed:** directly supported by event, report or authorized lab evidence.
- **Correlated:** records linked by matching identifiers and a documented time window.
- **Inferred:** plausible explanation not directly confirmed.
- **Not verified:** telemetry or access was insufficient.
- **Tenant-verified:** only when observed in an authorized tenant and supported by dated evidence.

Include root cause (or unresolved hypotheses), impact, control coverage limitations, corrective action, residual risk, owner and follow-up date.

## Quick review

Before declaring an advanced-security incident resolved:

- [ ] The inspected path and policy scope are confirmed.
- [ ] Evidence is correlated by stable identifiers, not time alone.
- [ ] Each control's coverage and limitations are documented.
- [ ] Missing telemetry is not treated as a clean verdict.
- [ ] Remediation is approved, tested and reversible.
- [ ] Sensitive data and secrets are removed from the ticket.
- [ ] Study, lab practice and tenant verification are clearly distinguished.
