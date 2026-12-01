# Network Prerequisites Troubleshooting

```mermaid
flowchart TD\ Failure[Network connection issue] --> Peer[Peer and WAN reachability]
 Peer --> Firewall[Firewall/NAT rules]
 Firewall --> Tunnel[Tunnel negotiation/state]
 Tunnel --> Route[Routes and CIDRs]
 Route --> Return[Return path]
 Return --> DNS[DNS if hostname involved]
 DNS --> App[Target TCP/application test]
```

Collect interface status, public peer, route tables, firewall/NAT logs, packet counters and test source/destination. Confirm supported ports/protocols from Cisco documentation.
