# Lesson 3 — Resource Connectors and Connector Groups — Troubleshooting

## Investigation sequence

1. **Scope the failure.** Record timestamp, user, source location, endpoint, connection method, private resource, address/port and whether the issue affects one user, one resource, one connector group or many resources.
2. **Validate identity and policy.** Confirm the user is active, expected groups are present, the resource is correctly defined, the intended connection method is enabled, and the matching Private Access Rule has the expected source, destination, conditions and action.
3. **Check connector assignment and health.** Confirm the Private Resource is associated with the intended Connector Group and inspect the state of every connector in that group.
4. **Test the resource path from the connector environment.** Check FQDN resolution using the intended internal DNS, route selection, firewall/security-group rules and TCP reachability to the configured destination port.
5. **Check the application.** Confirm the service is listening on the expected interface and port, TLS/certificate behavior is valid where applicable, and application-side authentication/authorization succeeds.
6. **Correlate evidence.** Align Secure Access events, endpoint/client logs, connector logs, DNS/firewall telemetry and application logs using timestamps.
7. **Retest safely.** After a scoped correction, repeat both an allowed test and a denied test to ensure the fix has not widened access.

## Symptom-to-investigation matrix

| Symptom | First checks | Evidence that helps isolate it |
|---|---|---|
| User authenticates but is denied | Group membership, Private Resource, rule source/destination/action, posture | Identity/group snapshot and matched policy event |
| Resource is not reachable for all users | Resource address/port, connector group association, group health | Resource configuration and connector group status |
| One connector is unhealthy | VM/host state, connector service, supported version, outbound connectivity | Connector health details and host/service logs |
| Connector group is healthy but TCP connection times out | Internal route, firewall/security group, destination listener | Route and firewall logs plus a destination port test |
| FQDN fails but direct IP test succeeds | Internal DNS server selection, record and search suffix | DNS query and response from the connector environment |
| Only one resource in a group fails | Resource-specific DNS, port, route, ACL and application health | Side-by-side tests to a healthy and failing resource |
| Intermittent failures under load | Connector capacity, resource-side limits, distribution and health | Time-correlated utilization, connection and application metrics |
| Browser-based access fails while client-based works | Browser URL, HTTP/HTTPS compatibility, resource configuration, certificate and browser session constraints | Browser error, resource configuration and relevant service event |
| User retains access after a mover/leaver change | Provisioning state, old group removal, active sessions, tokens and app-side entitlements | Before/after group state, session evidence and application audit |

## ABC Corp worked example

A remote HR user can sign in but receives a timeout opening the HR Portal at `10.10.10.50:443`.

- If the user is denied by policy, investigate the HR group, Private Resource and rule before troubleshooting the connector.
- If policy allows the request, verify the assigned Connector Group and individual connector health.
- From the connector environment, resolve the HR Portal name using the configured internal DNS and test the expected TCP port.
- If DNS and TCP succeed, inspect the HR Portal listener, TLS behavior and application logs.
- Repeat with an authorized HR test user and a Finance test user. The HR user should receive only the approved HR access; the Finance user should remain denied.

## Important distinctions

- A connector being online does not prove that the private application is healthy.
- A network tunnel group and a Resource Connector Group are different connection methods.
- Do not widen a rule to `Any` or bypass posture requirements as a first troubleshooting step.
- Do not infer a root cause from a single dashboard status. Correlate evidence across the complete path.

## Evidence record

Capture the date/time and timezone, test identity and groups, endpoint and source network, connection method, Private Resource and port, matching rule, connector/group, DNS result, route/firewall result, application response and the final allow/deny outcome.
