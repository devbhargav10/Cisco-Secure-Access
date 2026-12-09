# Module 1 — Secure Web Gateway (SWG) — Knowledge Check

1. **What is the difference between a proxy, traffic steering and SWG?**
   - A proxy is a forwarding mechanism; traffic steering selects the path; SWG is the security service applying web policy and inspection.
2. **Does enabling SWG prove every internet request is inspected?**
   - No. The traffic must be steered to the service and fall within supported protocols, destinations and policy scope.
3. **How does SWG differ from DNS security?**
   - DNS security evaluates domain-resolution requests. SWG evaluates eligible web requests and can apply URL, threat, file and content controls.
4. **Why can a PAC file leave application traffic outside SWG?**
   - PAC is used by supported proxy-aware clients/apps; applications that ignore proxy settings or use another route may bypass it.
5. **What role does TLS inspection play?**
   - It enables content-level inspection of eligible encrypted traffic when decryption, certificate trust, policy and compatibility requirements are met.
6. **A website is not blocked. What should be proven before changing policy?**
   - Identify user/device, destination, steering path, matched rule, inspection profile, action and event evidence.
