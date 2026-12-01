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
