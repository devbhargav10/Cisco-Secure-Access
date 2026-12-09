# Module 1 — Secure Web Gateway (SWG) — Troubleshooting

## Investigation sequence
1. Capture user, device, location, application, destination URL and timestamp.
2. Prove the request is steered to Secure Access.
3. Confirm SWG is enabled for the identity and traffic scope.
4. Identify the matched policy/profile and actual action.
5. Correlate event details with the client result.

## Decision tree
```mermaid
flowchart TD
 A[Web request not protected as expected] --> B{Request reaches Secure Access?}
 B -->|No| C[Check PAC, client, tunnel, route and bypass]
 B -->|Yes| D{SWG policy/profile applies?}
 D -->|No| E[Check identity, destination, service scope and exclusions]
 D -->|Yes| F{Expected action enforced?}
 F -->|No| G[Check Monitor/Allow, exceptions and enforcement evidence]
 F -->|Yes| H[Check client outcome and destination response]
```

## Evidence checklist
- User/group, endpoint and network location.
- PAC/proxy/client/tunnel state and egress path.
- Destination URL/domain and protocol.
- Matched rule, profile, action and event ID.
- TLS/decryption state where relevant.
- Bypass, exception or unsupported-protocol condition.

Do not treat a dashboard summary as proof that a specific request was blocked. Correlate the individual transaction.
