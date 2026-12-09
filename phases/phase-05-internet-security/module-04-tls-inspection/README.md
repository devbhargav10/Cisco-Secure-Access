# Module 4 — TLS Inspection


## Why TLS inspection matters

HTTPS encrypts traffic between a client and a website. Encryption protects confidentiality, but it can prevent a security gateway from inspecting protected content. Where permitted and configured, TLS inspection allows the service to decrypt, inspect, apply policy, and re-encrypt traffic.

## Conceptual flow

```mermaid
flowchart LR
  C[Client] -->|TLS session 1| S[Secure Access]
  S --> D[Decrypt]
  D --> I[Inspect and apply policy]
  I --> E[Re-encrypt]
  E -->|TLS session 2| W[Website]
```

## Certificate trust

During decryption, the service presents a certificate that the endpoint must trust. If the required root CA is not trusted, the browser may show a certificate warning.

Enterprise certificate distribution may use Group Policy or another endpoint-management method. Cisco documentation describes Cisco-provided and custom CA-signed certificate approaches. Confirm the currently supported options before deployment.

## Common failure causes

| Symptom | Investigation |
|---|---|
| Browser certificate warning | Missing or untrusted root certificate |
| Intermittent inspection failure | Certificate expiry, deployment scope or chain |
| One application fails | Application-specific trust or certificate pinning |
| Sensitive application breaks | Whether it should be excluded from decryption |
| Inspection absent | Whether traffic is steered and decryption policy applies |

Not every destination should be decrypted. Privacy, legal requirements, certificate pinning and application compatibility must be considered.

## Read-only Windows checks

```powershell
Get-DnsClientServerAddress
Resolve-DnsName www.microsoft.com
netsh winhttp show proxy
Get-ChildItem Cert:\LocalMachine\Root |
    Select-Object Subject, Issuer, NotAfter
```

WinHTTP proxy settings and browser proxy/PAC settings are not necessarily identical. These commands inspect local Windows state; they do not prove Secure Access enforcement.

## Production checklist

- Define inspection scope and exclusions.
- Plan trusted certificate distribution.
- Test managed endpoints and critical applications.
- Document privacy and compliance requirements.
- Monitor certificate expiry.
- Establish a rollback plan.


## TLS inspection lifecycle
```mermaid
sequenceDiagram
 participant C as Client
 participant P as Secure Access inspection proxy
 participant D as Destination
 C->>P: TLS connection request
 P->>P: Match identity, destination and decryption policy
 alt Inspection applies
  P-->>C: Present certificate signed by trusted inspection CA
  C->>P: Encrypted client-side session
  P->>D: Establish destination-side TLS session
  P->>P: Inspect eligible decrypted content
 else Inspection excluded or unsupported
  P->>D: Pass through according to configured behavior
 end
 D-->>P: Destination response
 P-->>C: Return response over client session
```
