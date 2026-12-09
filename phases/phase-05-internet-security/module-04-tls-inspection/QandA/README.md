# Module 4 — TLS Inspection — Knowledge Check

1. **Why is TLS inspection used?**
   - HTTPS encrypts application content. Authorized inspection can decrypt eligible traffic so security controls can evaluate its content.
2. **What must an endpoint trust for TLS inspection?**
   - The organization-approved inspection CA certificate chain must be trusted by the relevant client/application.
3. **Why can certificate pinning break inspection?**
   - A pinned application expects a specific certificate/key and may reject the certificate presented by an inspection proxy.
4. **Does installing the inspection certificate guarantee all HTTPS traffic is inspected?**
   - No. Policy scope, identity, destination exclusions, protocol support, application compatibility and traffic steering still determine coverage.
5. **How is TLS decryption different from decrypting a password-protected ZIP?**
   - TLS decryption exposes the transport payload; file-level encryption protects the file contents independently and may remain opaque.
6. **What evidence helps diagnose a TLS failure?**
   - Client certificate trust, hostname/chain errors, policy/decryption scope, destination exception, application behavior and Secure Access events.
