# Lesson 5 — Cisco Secure Client vs Browser-Based Private Access


## Two private access methods

Cisco Secure Access supports client-based and browser-based Zero Trust Access. They solve related use cases but are not interchangeable.

## Client-based Zero Trust Access

Cisco Secure Client is installed on the employee endpoint and configured for private access.

Advantages described in the course material:
- Supports applications using different protocols, subject to documented requirements and limitations.
- Offers more endpoint posture options.
- Suitable for managed employee devices.
- Can support multiple private applications through configured policy.

Potential application limitations include client-to-client communication, server-initiated connections to the client, need for a unique client IP, or ICMP checks before TCP/UDP communication. Check documented application requirements.

## Browser-based Zero Trust Access

Useful when a contractor or BYOD user needs temporary access without installing Cisco Secure Client.

Requirements described in the course material:
- Application uses HTTP or HTTPS.
- Browser-based access is enabled for the private resource.
- A remote-access URL is configured and distributed.
- Identity and access rules are in place.
- Application is compatible with browser-based access.

Browser-based posture offers fewer endpoint checks than client-based posture. Cisco currently documents a maximum of 30 minutes for the Browser-Based Connection (BAP) session timer; this is not the same as the user's application login session or every browser idle timeout.

## Comparison

| Feature | Client-based | Browser-based |
|---|---|---|
| Secure Client | Required | Not required |
| Access method | Client handles configured application traffic | Browser |
| Protocols | Supported protocols | HTTP/HTTPS |
| Device posture | More options | Fewer options |
| Typical fit | Managed employees | Contractors/BYOD where suitable |
| Address | Configured private resource | Configured remote-access URL |

Do not assume browser-based access is automatically safer. Identity, policy, application security and session controls still matter.


## Connection-method selection
```mermaid
flowchart TD
 A[User needs private resource] --> B{Managed device with Secure Client?}
 B -->|Yes| C[Client-based ZTA]
 B -->|No| D{Browser-compatible HTTP/HTTPS app?}
 D -->|Yes| E[Browser-based / clientless ZTA]
 D -->|No| F[Assess another supported access method]
 C --> G[Client-based posture and resource requirements]
 E --> H[Browser-based posture and 30-minute BAP session maximum]
 G --> I[Identity and private access policy]
 H --> I
 I --> J[Private resource via Secure Access]
```

The 30-minute maximum is documented for the Browser-Based Connection (BAP) session timer. Browser-managed ZTA session idle timeouts and application sign-in/session timeouts are separate concepts; do not confuse them.
