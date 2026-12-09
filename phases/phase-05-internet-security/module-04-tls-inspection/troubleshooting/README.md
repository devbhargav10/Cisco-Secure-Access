# Module 4 — TLS/SSL Inspection — Troubleshooting

## Symptom-to-check mapping
- **Browser certificate warning:** verify inspection CA chain, endpoint trust store, hostname and certificate validity.
- **One application fails only when decrypted:** investigate certificate pinning, mutual TLS, unsupported protocol or application compatibility.
- **Traffic works but content controls do not trigger:** prove the connection is decrypted and the correct profile/rule applies.
- **Some sites are not decrypted:** inspect policy exclusions, privacy exceptions, unsupported cipher/protocol and bypass.
- **Performance or handshake failures:** compare affected and unaffected destinations, TLS versions, client behavior and service events.

## Decision tree
```mermaid
flowchart TD
 A[TLS inspection problem] --> B{Traffic reaches Secure Access?}
 B -->|No| C[Fix steering first]
 B -->|Yes| D{Decryption policy applies?}
 D -->|No| E[Check identity, destination, rule and exclusions]
 D -->|Yes| F{Client trusts inspection CA?}
 F -->|No| G[Deploy and validate approved certificate chain]
 F -->|Yes| H{Application compatible with inspection?}
 H -->|No| I[Assess pinning, mTLS and supported exception]
 H -->|Yes| J[Check decrypted transaction and security event]
```

Never disable inspection globally as the first response. Scope any exception narrowly, document its owner and expiry, and apply compensating controls.
