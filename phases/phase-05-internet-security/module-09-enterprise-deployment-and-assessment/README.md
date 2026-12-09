# Module 9 — Enterprise Deployment and Assessment


## ABC Corp deployment design

- Delhi and Mumbai branches use the intended network-based traffic steering architecture.
- Approximately 100 remote Windows users use the configured endpoint-based protection path.
- PAC is evaluated for supported browser-specific steering needs.
- DNS-layer security and SWG are designed as complementary controls.
- TLS inspection includes certificate distribution, exclusions, privacy review and compatibility testing.
- Internet rules are designed around identity, destinations and explicit actions.
- Malware and file inspection are enabled only where supported and appropriate.
- Events and reports are part of acceptance testing.

This is a proposed learning design, not a verified tenant configuration.

## Staged rollout

### Stage 1 — Observe
- Inventory users, sites, applications and traffic paths.
- Confirm steering.
- Review policy matches and false positives.
- Validate certificate trust and application compatibility.

### Stage 2 — Controlled enforcement
- Enforce high-confidence malicious destination and malware controls.
- Introduce category and URL restrictions with approved exceptions.
- Validate legitimate business workflows.

### Stage 3 — Production hardening
- Review bypasses and exclusions.
- Monitor certificate expiry and policy changes.
- Test branch and roaming-user paths.
- Maintain incident runbooks and rollback procedures.

## Final assessment scenarios

1. Mumbai users download malware because their traffic may bypass Secure Access. Explain how you prove the path before changing policies.
2. A browser shows a certificate warning after TLS inspection is enabled. Identify endpoint trust and certificate-chain checks.
3. A malicious domain resolves successfully, but a specific URL is blocked by web policy. Explain the distinction between DNS and SWG.
4. A user uploads a confidential HR document to a permitted cloud service. Explain why malware inspection and DLP may produce different decisions.
5. A policy appears correct but no event is recorded. Investigate steering, inspection scope, policy matching and logging.

## Completion criteria

You should be able to explain SWG, PAC, Secure Client and tunnel steering; DNS security; TLS inspection and certificate trust; internet rule design; threat/file inspection; and the traffic-path → enforcement → evidence troubleshooting method.


## Enterprise rollout lifecycle
```mermaid
flowchart LR
 A[Requirements and traffic inventory] --> B[Design identity, steering and policy]
 B --> C[Build pilot scope]
 C --> D[Monitor and collect baseline]
 D --> E[Tune false positives and exceptions]
 E --> F[Negative and positive acceptance tests]
 F --> G[Phased enforcement]
 G --> H[Operational handover and periodic review]
 H --> I[Measure coverage and improve]
 I --> B
```
