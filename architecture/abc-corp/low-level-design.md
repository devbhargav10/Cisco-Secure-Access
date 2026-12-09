# ABC Corp — Low-Level Design (LLD) starter

Exact values are deliberately left open until discovered and approved.

| Area | Working design | Values to confirm |
|---|---|---|
| Branches | IPsec to Secure Access | Peer IPs, tunnel parameters, routes, redundancy, MTU |
| HR app | Private resource via RC | FQDN/IP, port, protocol, DNS, certificate |
| Resource Connector | Connector group in private network | Host sizing, OS support, outbound reachability, HA |
| Internet | SWG/proxy steering | Steering method, exclusions, DNS, TLS inspection |
| Remote users | Supported client/remote steering | Client deployment, posture, split-tunnel behaviour |

## Identity and policy
- Directory source: Active Directory (learning assumption); document the authoritative user/group source.
- Identity provider: Microsoft Entra ID (illustrative federation provider).
- Provisioning: identify the configured SCIM source and attribute/group mapping; if Entra is the SCIM provider, validate AD-to-Entra directory synchronization separately.
- Example groups: HR, Finance, General Employees, IT Administrators.
- HR portal: allow HR group only; do not grant broad internal-network access.
- Validate group sync, overlapping memberships, policy scope and precedence.
- Authentication is not authorisation.

## Acceptance tests
| Test | Expected result |
|---|---|
| HR user to HR portal | Allowed through private access path |
| Non-HR user to HR portal | Denied |
| User web browsing | SWG policy applies when traffic is steered |
| Remote HR user | Allowed only via approved remote path and policy |
| Non-compliant device | Restricted if posture policy is configured |
| RC failure | Designed fail/HA behaviour and alert verified |

Record change window, rollback, owners, monitoring and test evidence before production.