# Lesson 8 — Branch Access vs Remote-User Access


## Different locations can use different connectivity paths

ABC Corp has Delhi and Mumbai branches plus remote employees. They do not necessarily use the same private connectivity mechanism.

| Use case | Example connectivity |
|---|---|
| Delhi branch to Secure Access | Site-to-site IPsec network connection |
| Mumbai branch to Secure Access | Site-to-site IPsec network connection |
| Remote employee to HR Portal | Zero Trust Access through assigned Resource Connector path |
| Contractor to HR Portal | Browser-based ZTA if suitable |
| Employee internet browsing | SWG through configured steering |

## Important distinction

Network tunnel groups direct traffic from branch, on-premises and remote network connections to private and internet destinations. Resource Connector groups provide the private connectivity path for Zero Trust Access to assigned resources.

A branch IPsec tunnel does not automatically mean branch users are using the Resource Connector path. The same application may be reached through different paths depending on user location and connection method.

A Resource Connector is not intended to be the general internet proxy for all browsing. Keep private application access separate from public internet protection.


## Branch and remote path overview
```mermaid
flowchart TB
 subgraph Branches
  DEL[Delhi users] --> DFW[Delhi edge]
  MUM[Mumbai users] --> MFW[Mumbai edge]
 end
 subgraph Cloud[Cisco Secure Access]
  SA[Identity and policy]
  SWG[SWG for steered internet traffic]
  ZTA[Private access enforcement]
 end
 REM[Remote managed user] --> CLIENT[Secure Client / client-based ZTA]
 DFW -->|Site IPsec| SA
 MFW -->|Site IPsec| SA
 CLIENT --> SA
 ZTA --> RC[Resource Connector Group]
 RC --> HR[Private HR Portal]
 SWG --> WEB[Public internet]
```

This is a logical comparison, not a statement that every flow from a branch or endpoint follows every box. Confirm the selected connection method and route for each user population and destination.
