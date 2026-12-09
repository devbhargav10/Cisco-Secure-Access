# Module 2 — Traffic Steering and PAC Files — Troubleshooting

## Common symptoms
- **Browser goes direct:** inspect the delivered PAC URL, PAC syntax, matching conditions and DIRECT return value.
- **One application bypasses proxy:** confirm that application honors system proxy/PAC settings; inspect WinHTTP, app-specific proxy and routing.
- **Internal sites fail:** validate internal-domain exceptions, DNS resolution and proxy reachability.
- **Proxy unavailable:** inspect proxy host/port reachability and documented fail-open/fail-closed behavior.
- **Only some users affected:** compare PAC assignment, user/device policy, network location and cached configuration.

## Decision tree
```mermaid
flowchart TD
 A[Traffic not following expected proxy path] --> B{Application uses PAC/system proxy?}
 B -->|No| C[Inspect app-specific proxy or route]
 B -->|Yes| D{Correct PAC delivered?}
 D -->|No| E[Check assignment, URL, cache and configuration]
 D -->|Yes| F{PAC returns PROXY for destination?}
 F -->|No / DIRECT| G[Review match logic and bypass list]
 F -->|Yes| H{Proxy reachable?}
 H -->|No| I[Check DNS, route, firewall and proxy availability]
 H -->|Yes| J[Correlate Secure Access event and matched policy]
```

## Test matrix
Test internal FQDN, public HTTPS site, blocked test destination, proxy-unavailable condition and at least one non-browser application. Capture PAC result and actual egress for each.
