# Module 8 — Internet Security Monitoring and Troubleshooting


## The three-stage troubleshooting model

1. **Traffic path:** Is the traffic reaching Cisco Secure Access?
2. **Inspection and enforcement:** Is the intended security inspection applied?
3. **Evidence:** What do events and reports show?

Do not start by assuming the policy is wrong.

## Troubleshooting matrix

| Symptom | First checks |
|---|---|
| One branch bypasses SWG | Tunnel state, routing, traffic selection, local internet breakout |
| Remote user not inspected | Secure Client modules, configuration, endpoint connectivity |
| PAC user bypasses proxy | PAC delivery, URL match, DIRECT exceptions |
| DNS threat not blocked | DNS resolver path, client/network DNS settings, domain policy |
| HTTPS inspection fails | Root certificate trust, certificate chain, pinning, exclusions |
| URL category rule not applied | SWG steering, identity, destination/category match, rule scope |
| Malware download allowed | Traffic path, TLS decryption, file support, threat controls, exceptions |
| Unexpected block | Rule match, identity, category, exception and event evidence |

## Evidence to collect

- User and device identity.
- Source location and connection method.
- Destination domain/URL and timestamp.
- Tunnel/client/PAC/DNS state.
- Decryption and certificate status where relevant.
- Matched policy and action.
- Security event and report details.
- Reproduction result.

## Windows diagnostics

```powershell
Get-DnsClientServerAddress
Resolve-DnsName example.com
netsh winhttp show proxy
Test-NetConnection example.com -Port 443
```

These commands provide endpoint-side clues only. Pair them with Secure Access event evidence and network-side validation.


## Internet security investigation flow
```mermaid
flowchart TD
 A[User reports unexpected result] --> B[Record user, device, time, URL and activity]
 B --> C{Traffic reaches service?}
 C -->|No| D[Investigate steering and bypass]
 C -->|Yes| E{Correct service and inspection applied?}
 E -->|No| F[Review TLS, DNS, threat profile and policy scope]
 E -->|Yes| G[Review matched rule and action]
 G --> H[Correlate event, endpoint and destination evidence]
 H --> I{Reproducible?}
 I -->|No| J[Check intermittent path, cache and timing]
 I -->|Yes| K[Document root cause and validated remediation]
```
