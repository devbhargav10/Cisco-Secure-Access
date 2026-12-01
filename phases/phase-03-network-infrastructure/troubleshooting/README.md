# Phase 3 — Troubleshooting

For tunnel-up/traffic-down cases:
1. Confirm tunnel state and counters.
2. Verify route and traffic selector coverage.
3. Check source/destination, protocol and port.
4. Verify DNS and destination mapping.
5. Test return path and firewall rules.
6. Check MTU/fragmentation and TCP handshake.
7. Correlate service events with timestamps.

No SYN-ACK can indicate filtering, missing route, unavailable service or return-path failure; it does not alone identify the dropping component.