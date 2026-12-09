# Module 2 — Traffic Steering and PAC Files — Knowledge Check

1. **What does a PAC file do?**
   - A PAC file is a JavaScript function that returns how a supported client should handle a URL, such as using a proxy or going direct.
2. **What does a DIRECT result mean?**
   - The client is instructed not to use the configured proxy for that request; the request may therefore bypass that proxy inspection path.
3. **Why does a PAC file not guarantee all Windows traffic is steered?**
   - PAC applies only to applications that support and use the relevant proxy configuration. Other applications may use WinHTTP, direct sockets, VPN routes or their own proxy settings.
4. **How do PAC, routing and DNS differ?**
   - PAC selects proxy behavior, routing selects the network next hop, and DNS resolves names to addresses. They can interact but are not interchangeable.
5. **How would you prove a user is bypassing the proxy?**
   - Inspect effective PAC/proxy settings, reproduce a known destination, compare egress and Secure Access events, and check direct/bypass rules.
6. **What should be tested after changing a PAC file?**
   - Proxy and DIRECT destinations, internal domains, failover behavior, browser and non-browser applications, and the resulting service events.
