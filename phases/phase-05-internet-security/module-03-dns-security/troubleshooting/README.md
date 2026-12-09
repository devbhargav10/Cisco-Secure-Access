# Module 3 — DNS Security — Troubleshooting

## Investigation sequence
1. Identify the endpoint resolver and actual DNS destination.
2. Query the same FQDN from the affected endpoint and a known-good test point.
3. Check split-DNS, VPN/client state, encrypted DNS and local resolver settings.
4. Review domain classification, policy scope, exceptions and cache/TTL.
5. Correlate DNS events with subsequent web/proxy events.

## Decision tree
```mermaid
flowchart TD
 A[Expected DNS block did not occur] --> B{Query reaches protected resolver?}
 B -->|No| C[Check DHCP, local DNS, VPN, DoH/DoT and bypass]
 B -->|Yes| D{Domain classified and policy applies?}
 D -->|No| E[Check domain category, threat intel, policy and exceptions]
 D -->|Yes| F{Cached answer or stale verdict?}
 F -->|Yes| G[Check TTL, cache and resolver behavior]
 F -->|No| H[Review DNS event and actual response]
 H --> I[Correlate with web request and destination]
```

## Common pitfalls
- DNS allow is not a verdict on the full HTTPS URL or downloaded file.
- A DNS block can prevent resolution without producing an SWG content event.
- Split DNS may intentionally resolve internal and external names differently.
- Encrypted DNS or application-specific resolvers may use a path outside the expected resolver.
