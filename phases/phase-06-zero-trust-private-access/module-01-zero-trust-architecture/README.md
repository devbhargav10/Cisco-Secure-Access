# Lesson 1 — Zero Trust Architecture and Principles


## Why Zero Trust?

Traditional network access can grant a remote user connectivity to a broad network segment. Zero Trust focuses access decisions on the specific user, device, resource and configured conditions rather than assuming that network location alone makes a request trustworthy.

## Core principles

- Verify identity using the configured identity system.
- Apply least-privilege access to specific resources.
- Consider endpoint context and posture where supported.
- Evaluate each request against configured policy.
- Do not treat successful authentication as automatic authorization.
- Monitor and investigate access outcomes.

## ABC Corp example

Priya in HR requests the HR Portal. Rahul in Finance requests the same portal. Both may authenticate successfully, but only the user whose identity and policy conditions authorize the HR resource should receive access.

## Four separate questions

| Layer | Question |
|---|---|
| Authentication | Who are you? |
| Authorization | Are you allowed to access this resource? |
| Connectivity | Can the network path be established? |
| Application authorization | What can you do after reaching the application? |

A failure in any one layer can prevent successful access. Zero Trust does not eliminate the internal network or make the application disappear; it changes how users are permitted to reach it.


## Zero Trust request model
```mermaid
flowchart TD
 U[User and endpoint] --> ID[Authenticate identity]
 ID --> CTX[Evaluate identity and device context]
 CTX --> RES[Identify requested private resource]
 RES --> POL[Evaluate explicit access policy]
 POL -->|Permit| PATH[Establish scoped connectivity]
 POL -->|Deny| DENY[Block and record reason]
 PATH --> APP[Application authentication and authorization]
 APP --> LOG[Correlate access and application evidence]
```
