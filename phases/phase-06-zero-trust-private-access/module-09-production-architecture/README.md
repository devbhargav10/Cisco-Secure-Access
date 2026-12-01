# Lesson 9 — Production Architecture for ABC Corp


## Requirements from the course scenario

| Requirement | Illustrative design input |
|---|---|
| Employees | 300 |
| Branches | Delhi and Mumbai |
| Remote employees | 100 Windows users |
| Identity | AD and Entra ID |
| HR application | `10.10.10.50:443` |
| HR access | HR group only |
| Branch connectivity | IPsec |
| Remote private access | Zero Trust Access |
| Connector placement | Infrastructure able to reach HR |
| Internet security | SWG |

## Proposed logical design

```mermaid
flowchart TB
  subgraph Branches
    D[Delhi branch] -->|IPsec| SA[Cisco Secure Access]
    M[Mumbai branch] -->|IPsec| SA
  end
  subgraph Remote
    R[Remote Windows users<br/>Cisco Secure Client] -->|ZTA| SA
    C[Contractor browser] -->|Browser-based access| SA
  end
  SA -->|Private access policy| CG[Assigned Resource Connector Group]
  CG --> HR[Private HR Portal<br/>10.10.10.50:443]
  SA -->|Internet security steering| SWG[SWG / DNS security]
  SWG --> WEB[Public internet]
  AD[Active Directory] --> ENTRA[Microsoft Entra ID]
  ENTRA --> SA
```

Conceptual design only. Actual supported topology and traffic behavior depend on the selected Cisco Secure Access connection methods and configuration.

## Example access matrix

| User | HR Portal | Finance App | Internet |
|---|---|---|---|
| HR employee | Allow | Deny | SWG |
| Finance employee | Deny | Allow | SWG |
| IT employee | Explicit permission | Explicit permission | SWG |
| Contractor | Temporary browser access if approved | Deny | Defined policy |

## Production considerations

- Multiple connectors in the appropriate group.
- Connector sizing based on actual throughput and concurrency.
- Redundant IPsec connectivity where required.
- Redundant internal routing and firewalls.
- DNS server availability.
- Connector and tunnel health monitoring.
- Identity provisioning monitoring.
- Change control and rollback.
- Regular access reviews and testing.

Ensure every connector in a group can resolve and reach every private resource assigned to that group.
