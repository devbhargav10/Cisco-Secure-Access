# Policy design principles

- Start with business requirements and resource ownership.
- Separate authentication from resource authorisation.
- Scope rules explicitly to identities, devices, resources, destinations, activities and actions.
- Review overlapping groups and rule precedence.
- Use monitor/report mode to understand impact before broad blocking.
- Give exceptions an owner, reason, expiry/review date and compensating control.
- Test both authorised and unauthorised identities.
- Log policy decisions and define an operational review process.

```mermaid
flowchart TD
 A[Request] --> B{Authenticated?}
 B -->|No| X[Deny / authenticate]
 B -->|Yes| C{Context acceptable?}
 C -->|No| Y[Restrict or deny]
 C -->|Yes| D{Resource policy permits?}
 D -->|No| Z[Deny]
 D -->|Yes| P[Permit]
 P --> L[Log]
 X --> L
 Y --> L
 Z --> L
```