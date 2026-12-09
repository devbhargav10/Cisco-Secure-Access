# Module 3 — DNS Security — Knowledge Check

1. **What does DNS-layer security evaluate?**
   - Domain lookup requests and domain reputation/policy before a connection is established.
2. **Does a DNS allow result mean the HTTPS page is safe?**
   - No. DNS approval does not inspect the full URL, page content, downloaded file or application behavior.
3. **How is DNS security different from SWG URL filtering?**
   - DNS works at the domain-resolution layer; SWG can apply web request and content controls to eligible steered traffic.
4. **Why might a user bypass the intended DNS security service?**
   - Incorrect resolver settings, split DNS, local resolver behavior, VPN/client configuration, direct DNS or encrypted DNS can change the lookup path.
5. **A malicious domain resolves successfully. What do you check?**
   - Endpoint resolver, actual DNS path, domain classification, policy scope, cache/TTL, exceptions and DNS security events.
6. **Why should DNS and web events be correlated?**
   - A domain lookup and a later web request are different events; correlation helps determine whether the client reached the destination and which enforcement layer acted.
