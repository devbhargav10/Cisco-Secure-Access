# Module 3 — DNS Security


## DNS refresher

DNS translates a domain such as `www.example.com` into an IP address. DNS-layer security evaluates domain requests against security intelligence and organizational policy before the client establishes the destination connection.

## Conceptual flow

```mermaid
flowchart TD
  U[User requests a domain] --> D[Configured DNS resolver]
  D --> E[Domain reputation and policy evaluation]
  E -->|Permitted| R[Return DNS answer]
  E -->|Threat / blocked| B[Block DNS request]
  R --> C[Client attempts connection]
```

## DNS security versus SWG

| DNS-layer security | SWG |
|---|---|
| Evaluates domain-resolution requests | Evaluates web requests and traffic |
| Can block a malicious domain before connection | Can evaluate URL and web content when traffic is steered and inspected |
| Does not normally see the full URL path | Can evaluate full URLs when the relevant traffic is inspected |
| Useful for DNS-based threat blocking | Useful for URL, category, web and content controls |

A DNS-only deployment does not automatically provide URL-path enforcement. URL-based rules requiring SWG enforcement need the relevant traffic to be steered through SWG.

## ABC Corp example

Rahul receives a phishing link to a malicious lookalike sign-in domain. DNS security can block the domain-resolution request. If the domain resolves but a particular URL path or downloaded file is malicious, web-layer inspection may provide additional controls.

## Troubleshooting

If a domain is not blocked:
1. Confirm the endpoint is using the intended DNS configuration.
2. Check whether DNS requests reach the configured Secure Access DNS service.
3. Verify roaming/client or network DNS settings.
4. Check the domain and policy classification.
5. Review events and test again.

Do not conclude that SWG is broken solely because DNS security did not block a URL path.


## DNS security decision path
```mermaid
flowchart TD
 E[Endpoint requests a domain] --> R[Configured DNS resolver]
 R --> S[Secure Access DNS security evaluation]
 S --> V{Domain policy / reputation verdict}
 V -->|Block| B[Return block or sinkhole response as configured]
 V -->|Allow| A[Return DNS answer]
 A --> W[Subsequent web request]
 W --> SWG[SWG evaluates eligible steered web traffic]
 SWG --> LOG[Correlate DNS and web events]
 B --> LOG
```
