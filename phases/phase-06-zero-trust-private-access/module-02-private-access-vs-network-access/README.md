# Lesson 2 — Private Application Access vs Traditional Network Access


## Network access versus application access

A traditional VPN commonly provides network connectivity. Network ACLs and firewalls can restrict reachability, but the VPN model itself may expose a broader network scope than the user needs.

Application-oriented private access defines individual resources and evaluates who may access them.

## ABC Corp resource inventory

| Private resource | Example address | Port | Intended users |
|---|---|---:|---|
| HR Portal | `10.10.10.50` | 443 | HR |
| Finance App | `10.10.10.60` | 443 | Finance |
| Internal DNS | `10.10.10.10` | 53 | Required clients |
| File Server | `10.10.10.70` | 445 | Approved departments |

## Example

Priya can access the HR Portal. Rahul can access the Finance App. Neither should receive access to the other's application unless a separate rule explicitly permits it.

## Important distinctions

- A Private Resource describes the destination.
- A private destination is the network endpoint or service being reached.
- A connector group supplies the supported private connectivity path.
- An access rule determines which identities may use that path.

Do not treat these terms as interchangeable.


## Connectivity scope comparison
```mermaid
flowchart LR
 U[Remote user] --> VPN[Network VPN]
 VPN --> NET[Authorized network ranges]
 U --> ZTA[Zero Trust Access]
 ZTA --> RULE[Identity and resource policy]
 RULE -->|Allowed| APP[Specific private application]
 RULE -->|Denied| BLOCK[No application path]
```

The diagram is conceptual: a VPN can also be constrained by ACLs and policy, and ZTA still depends on network reachability and application authorization. Compare the effective access scope, not product labels alone.
