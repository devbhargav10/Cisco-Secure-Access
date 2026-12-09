# Module 5.1 — Secure Web Gateway (SWG)


## Why SWG exists

Without a security enforcement point, a user's device may connect directly to a website. The organization can lose visibility and control over phishing, malicious downloads, prohibited destinations, and sensitive uploads.

A Secure Web Gateway is the security service that evaluates and protects web traffic before permitted traffic proceeds to the public internet.

## Conceptual traffic flow

```mermaid
flowchart LR
  U[Employee device<br/>Delhi / Mumbai / remote] --> S[Traffic steering]
  S --> SWG[Cisco Secure Access SWG]
  SWG --> P[Policy and security inspection]
  P -->|Allowed| I[Public internet]
  P -->|Blocked| X[Block / event]
```

## What SWG can evaluate

| Control | Question |
|---|---|
| URL filtering | Is this website or URL permitted? |
| DNS security | Is the requested domain malicious or prohibited? |
| Threat protection | Does the request or destination match threat intelligence or policy? |
| Malware inspection | Does a downloaded file appear malicious? |
| TLS inspection | Can encrypted traffic be decrypted and inspected where configured? |
| Data protection | Does the transfer contain sensitive information covered by DLP? |

These controls are related, not interchangeable. DNS security can block a malicious domain without inspecting the contents of an HTTPS session.

## Proxy, steering and SWG

- **Proxy:** mechanism that forwards web requests on behalf of a client.
- **Traffic steering:** method that directs traffic to a security service.
- **SWG:** security service that evaluates and protects web traffic.

Cisco Secure Access can receive traffic through supported methods such as PAC files, Cisco Secure Client, and network tunnels. The chosen method and supported scope must be checked against the current deployment.

## ABC Corp design exercise

Plan internet protection for Delhi and Mumbai branches plus remote Windows users. Identify the source of traffic, steering method, expected SWG service, applicable policy, and evidence required to prove that traffic was inspected.

## Engineering takeaway

Do not begin by editing a rule when a user reports that a website is not blocked. First prove that the relevant traffic reaches the enforcement point.


## Consolidated SWG policy and inspection model

SWG is the policy and security enforcement service; proxying and traffic steering are delivery mechanisms. After steering, determine whether TLS inspection applies to the user, destination, protocol and policy. If traffic is not decrypted, only metadata or other available controls may apply. Certificate trust, certificate pinning, privacy exclusions, unsupported protocols and bypasses can affect inspection coverage. DNS security can make a domain-level decision without inspecting the content of an HTTPS session.

```mermaid
flowchart TD
 U[Endpoint or branch] --> ST[Configured steering]
 ST --> SWG[Secure Web Gateway]
 SWG --> TLS{TLS inspection applicable and trusted?}
 TLS -->|Yes| CONTENT[Inspect eligible decrypted content]
 TLS -->|No| META[Use available metadata and controls]
 CONTENT --> RULE[Evaluate applicable policy]
 META --> RULE
 RULE -->|Allow| WEB[Destination]
 RULE -->|Block| DENY[Block and event]
 RULE --> LOG[Record evidence]
```
