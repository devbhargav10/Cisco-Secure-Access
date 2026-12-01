# Phase 3 — QandA

**Q: The IPsec tunnel is up, so is the application guaranteed to work?**  
A: No. Confirm routes, traffic selectors/scope, DNS, return routing, MTU, destination policy and application reachability.

**Q: Does a successful ping prove that a TCP application port works?**  
A: No. ICMP reachability and TCP service reachability are separate tests.