# Cisco Secure Access Fundamentals

## Security service mental model
Secure Access is studied as a cloud-delivered security and access service for distributed users, devices, private applications and internet/SaaS destinations. The exact set of enabled capabilities depends on subscription, configuration, region and product release.

```mermaid
flowchart LR
  User[User and device] --> Context[Identity and device context]
  Context --> Path[Traffic or application path]
  Path --> Decision[Policy evaluation]
  Decision --> Service[SWG / ZTNA / DLP / threat controls]
  Service --> Destination[Internet, SaaS or private app]
  Service --> Evidence[Events, reports and investigation]
```

## Keep these concepts separate
- Identity authentication is not the same as provisioning.
- Provisioning is not the same as authorization.
- Network tunnel connectivity is not the same as private application authorization.
- Traffic steering is not the same as security inspection.
- Connector health is not proof that the target application is healthy.
- DLP is not malware detection.
- A policy rule is only relevant if the user's traffic reaches the policy enforcement path.

## Six questions for troubleshooting
1. Who is connecting? Check identity, IdP and group membership.
2. What is the device/context? Check client state and posture signals where applicable.
3. What is being accessed? Identify web, SaaS, private app or network destination.
4. How does traffic reach Secure Access? Check tunnel, client, proxy, steering and bypass.
5. Which policy decides? Check scope, match conditions, precedence and action.
6. Where is the evidence? Correlate events, logs, reports and application-side results.

Do not start by changing policy. First establish identity, destination and traffic path.
