# Module 1: Tenant and Readiness

## Readiness checklist
- Confirm the correct tenant/organization and identifiers.
- Confirm subscriptions/features and supported use cases.
- Understand region/service location requirements and constraints.
- Collect sites, user population, endpoints, private applications and SaaS needs.
- Identify directory source, authentication provider and group ownership.
- Document change approvals, test users, rollback and stakeholders.

## Discovery workflow
```mermaid
flowchart TD
 Kickoff[Requirements kickoff] --> Tenant[Confirm tenant and service scope]
 Tenant --> Inventory[Users, sites, devices, apps]
 Inventory --> Identity[Identity and groups]
 Identity --> Network[Connectivity, DNS and routes]
 Network --> Security[Policies and security needs]
 Security --> Readiness[Readiness gaps and plan]
 Readiness --> Approval[Review and change approval]
```

## ABC Corp discovery inventory
Scenario facts: ~300 employees; Delhi and Mumbai branches; ~100 remote Windows users; AD and Entra; HR Portal at 10.10.10.50:443. Treat these as design exercise assumptions. Confirm site CIDRs, WAN devices, ISP/public peers, firewall rules, internal DNS, application owner, ports, identity/group structure and test account details before implementation.

## Deliverables
Tenant readiness sheet, requirements matrix, network inventory, identity mapping, application inventory, open-questions list, test plan, change and rollback plan.
