# Phase 6 — Consolidated Knowledge Check

1. Explain the Zero Trust principle of least privilege using HR and Finance resources.
2. Compare traditional network access and application-oriented private access.
3. Explain the roles of Private Resource, Resource Connector, Connector Group and Private Access Rule.
4. Trace a private request from a remote user to `10.10.10.50:443`.
5. Compare client-based and browser-based Zero Trust Access.
6. Explain why an authenticated user can still be denied.
7. Explain how rule order, broad matches and default-block behavior affect a private access decision. Why should you inspect the tenant's current enforcement model instead of assuming generic first-match firewall semantics?
8. Describe the identity path in a hybrid AD/Entra ID environment, distinguishing authentication and provisioning.
9. Compare branch IPsec connectivity with remote-user ZTA through Resource Connectors.
10. Explain why a healthy connector does not prove the application is healthy.
11. Describe immediate leaver containment and why session revocation matters.

## Assessment standard

Strong answers distinguish identity, policy, connectivity and application layers; name evidence before proposing changes; and avoid treating branch tunnels and Resource Connector groups as interchangeable.


## Current Cisco documentation notes
- Private destinations are blocked by default until an explicit allow rule is configured.
- Cisco documents a broad-match enforcement model for new ZTA customers; traffic steering/interception and Access Policy evaluation are separate stages.
- For browser-based ZTA, correlate authorization and TCP connection lifecycle records by Event ID. Connection termination is not necessarily application logout.
- Browser-based BAP sessions have a documented maximum of 30 minutes; do not confuse this with the application's own session timeout.

See [SOURCES.md](../../../SOURCES.md) for current Cisco references.
