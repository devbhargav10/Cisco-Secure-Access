# Phase 6 — Zero Trust and Private Access

**Status: Learning completed (Phase 6 passed).** This records study completion, not live tenant verification.

## Purpose

Understand how employees access private applications from branches and remote locations without automatically receiving broad access to the corporate network. Learn how identity, private resources, Resource Connectors, access rules, endpoint posture and application reachability work together.

## ABC Corp learning scenario

- Delhi and Mumbai branch offices.
- Remote Windows employees.
- Active Directory and Microsoft Entra ID.
- HR Portal: `10.10.10.50:443`.
- HR group should access the HR Portal.
- Finance should not access the HR Portal.
- IT access is explicitly approved.
- Contractors may receive temporary browser-based access where suitable.

## Curriculum: Lessons 1–11

1. Zero Trust Architecture and principles.
2. Private application access vs traditional network access.
3. Resource Connectors and Connector Groups.
4. Private application traffic flow: DNS, routing, ports and connection path.
5. Cisco Secure Client vs browser-based private access.
6. Private Access Rules and policy evaluation.
7. Identity-based private access.
8. Branch access vs remote-user access.
9. Production architecture for ABC Corp.
10. Real-world troubleshooting and incident investigation.
11. Final enterprise assessment and operational review.

## Core distinctions

- A Private Resource identifies what must be accessed.
- A Resource Connector provides a private connectivity path for supported Zero Trust access.
- A Connector Group organizes connectors and assigned private resources.
- A Private Access Rule determines who can access a resource.
- A network tunnel and a Resource Connector Group are different connectivity constructs.
- Authentication, authorization, network connectivity and application authorization are separate checks.

## Completion standard

Be able to trace a request from user identity and endpoint through policy and private connectivity to the application, and isolate failures using evidence rather than guessing.
