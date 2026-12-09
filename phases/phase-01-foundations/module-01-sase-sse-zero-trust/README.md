# Module 1: SASE, SSE and Zero Trust Foundations

## Learning goals
- Explain why perimeter-only security assumptions weaken with distributed users, cloud applications and hybrid work.
- Distinguish SASE, SSE and Zero Trust without treating them as interchangeable product names.
- Map the security concepts to Secure Access capabilities at a high level.

## Core concepts
**SSE (Security Service Edge):** a cloud-delivered set of security services for users and traffic, commonly including web security, cloud-app controls, private access and data protection.

**SASE (Secure Access Service Edge):** a broader convergence of networking and security capabilities delivered as a cloud-centric service model.

**Zero Trust:** access is evaluated based on context and policy rather than implicitly trusted because of network location. Identity, device/context, resource and policy are important signals.

**VPN vs ZTNA:** a network VPN may provide connectivity to authorized network ranges; ZTNA is designed to scope access to designated applications/resources. The correct choice depends on requirements.

## Capability map (conceptual)
```mermaid
flowchart TD
 User[Users and devices] --> Access[Cloud access service]
 Access --> SWG[Secure Web Gateway]
 Access --> Private[Zero Trust private access]
 Access --> Cloud[Cloud app controls]
 Access --> Data[DLP / data controls]
 Access --> Network[Network connectivity]
 SWG --> Web[Internet destinations]
 Private --> Apps[Private applications]
 Network --> Branch[Branch networks]
```

## ABC Corp example
ABC Corp wants branch users, remote employees and SaaS users to receive consistent security. Branch network connectivity is handled separately from remote users' app-scoped private access. HR Portal access should be limited to HR identities, and internet traffic receives SWG controls only when it reaches the configured inspection path.

## Check your understanding
1. Why is being on a corporate network not sufficient proof of trust?
2. How is SASE broader than SSE?
3. Why are network VPN and ZTNA different access models?
4. Does configuring SWG mean all internet traffic is inspected? Why not?

## Sources to verify
Use Cisco Secure Access product documentation and Cisco's SASE/SSE terminology pages. Record the exact article URL, title, access date and whether a claim is product-specific or general industry terminology in `SOURCES.md`. This module is conceptual and does not assert tenant-specific behavior.


## Consolidated engineering mental model

The additional legacy notes are consolidated here: an access request depends on both the user's identity/context and the actual traffic path. A useful troubleshooting sequence is user/device → identity/context → traffic steering → policy decision → permitted destination or denial → event evidence. A configured SWG policy does not imply all internet traffic is inspected; only traffic that reaches the applicable enforcement path is in scope. Keep authentication, authorization, connectivity and application-side authorization separate.

```mermaid
flowchart TD
 U[User and device] --> ID[Identity and context]
 U --> PATH[Steered traffic path]
 ID --> DEC[Policy decision]
 PATH --> DEC
 DEC -->|Permit| DEST[Internet or scoped private resource]
 DEC -->|Deny| BLOCK[Block]
 DEC --> LOG[Decision evidence]
 DEST --> APP[Application-side authorization]
```
