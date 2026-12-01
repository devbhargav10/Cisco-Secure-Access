# Lesson 4 — Private Application Traffic Flow: DNS, Routing, Ports and Connection Path — Troubleshooting

## Investigation sequence

1. Confirm user identity and group membership at the source.
2. Confirm the intended Private Resource and destination address/port.
3. Confirm the requested client-based or browser-based connection method.
4. Confirm the correct Private Access Rule, source, destination, conditions and action.
5. Confirm assigned Connector Group health and connector-to-resource DNS/routing/firewall reachability.
6. Test the application listener and application response.
7. Correlate Secure Access events and endpoint/network evidence.

## Common failure patterns

| Symptom | Likely area |
|---|---|
| Authentication fails | IdP, MFA, account state |
| Auth succeeds, access denied | Group, policy, posture, rule order |
| Connector offline | Connector service, host resources, connectivity |
| Connector healthy, TCP timeout | Routing, firewall, server |
| FQDN fails, IP works | DNS |
| Browser method fails | Feature enablement, URL, HTTP/HTTPS compatibility |
| One branch fails | Tunnel, route, branch firewall |
| User retains access after leaver action | Sessions, tokens, provisioning and app authorization |

## Evidence discipline

A single symptom rarely proves root cause. Correlate endpoint, Secure Access, connector, firewall, DNS and application evidence.
