# Module 1 — Secure Web Gateway fundamentals

SWG applies web access and security policy to eligible traffic steered through the service. Controls can include destination/category policy, threat inspection and eligible TLS inspection; exact capabilities depend on subscription, deployment mode, policy and traffic type.

```mermaid
flowchart TD
 U[User / branch] --> ST[Traffic steering]
 ST --> SWG[Secure Web Gateway]
 SWG --> TLS{TLS inspection applicable?}
 TLS -->|Yes| INS[Inspect eligible content]
 TLS -->|No / bypass| META[Available controls]
 INS --> DEC{Policy decision}
 META --> DEC
 DEC -->|Allow| WEB[Internet]
 DEC -->|Block| BL[Block]
 DEC --> LOG[Log event]
```

TLS inspection requires certificate trust and careful exception handling. Privacy, certificate pinning, unsupported protocols and bypass policies affect coverage.