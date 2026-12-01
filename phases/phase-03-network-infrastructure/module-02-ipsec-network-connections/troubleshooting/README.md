# IPsec Troubleshooting

```mermaid
flowchart TD\ Issue[Branch traffic fails] --> Tunnel[Tunnel state and negotiation]
 Tunnel --> Route[Source/destination routes]
 Route --> ACL[Firewall/NAT and selectors as applicable]
 ACL --> Return[Return routing]
 Return --> DNS[Name resolution]
 DNS --> Port[Target TCP/UDP and app test]
 Port --> Events[Service events and edge logs]
```

Use both edge-side and service-side evidence. Don't assume an established tunnel guarantees correct routing or that an application failure is a tunnel issue.
