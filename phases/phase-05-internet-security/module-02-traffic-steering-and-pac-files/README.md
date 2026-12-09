# Module 2 — Traffic Steering and PAC Files


## Traffic steering methods

### A. PAC file

A Proxy Auto-Configuration file is a JavaScript-based file that tells a supported browser which proxy to use for a URL.

```javascript
function FindProxyForURL(url, host) {
    if (dnsDomainIs(host, ".abc.internal")) {
        return "DIRECT";
    }
    return "PROXY proxy.example.com:8080";
}
```

This is an educational example only. It is not a production Cisco PAC file. Actual proxy addresses and bypass conditions must come from the configured Secure Access environment.

`DIRECT` means the browser connects directly instead of using the proxy. Every bypass needs an explicit reason and review.

**Limit:** PAC primarily steers supported browser traffic. It does not automatically proxy every application on Windows. Do not assume PAC alone protects every DNS request or every application protocol.

### B. Cisco Secure Client

For roaming Windows users, the configured Secure Client modules can provide endpoint connectivity and internet security capabilities. The exact traffic scope depends on enabled modules and configuration.

### C. Network tunnels

Branch firewalls or routers can send intended internet-bound traffic through IPsec network tunnels to Secure Access. The tunnel must be configured with the correct routing and traffic selection.

A tunnel being UP does not prove all intended traffic is being sent through SWG.

## Comparison

| Method | Main use | Key validation |
|---|---|---|
| PAC | Browser traffic | PAC delivery, proxy selection, bypass list |
| Secure Client | Endpoint traffic | Client modules, policy, client health |
| Network tunnel | Branch/network traffic | Tunnel, routes, traffic selectors, firewall and egress path |

## ABC Corp design

A design to evaluate is network tunnels for Delhi and Mumbai branch traffic, Secure Client for roaming Windows users, and PAC where browser-specific steering is appropriate. These are design choices, not verified tenant settings.

## Validation checklist

- Confirm which users and applications are in scope.
- Verify the configured steering method on the endpoint or network.
- Check direct/bypass destinations.
- Confirm public IP/egress and Secure Access event evidence where applicable.
- Test a known allowed and known blocked destination.


## Traffic-path decision diagram
```mermaid
flowchart TD
 A[Application request] --> B{PAC / client / tunnel steering applies?}
 B -->|Proxy| C[Forward to configured proxy]
 B -->|Tunnel or client| D[Send through configured Secure Access path]
 B -->|Direct / bypass| E[Direct destination path]
 C --> F[Applicable SWG policy]
 D --> F
 E --> G[Outside this proxy inspection path]
 F --> H[Capture matched rule and event]
```
