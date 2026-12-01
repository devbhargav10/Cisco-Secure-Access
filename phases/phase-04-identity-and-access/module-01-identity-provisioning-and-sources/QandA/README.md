# Provisioning Q&A

**Q: Is provisioning the same as login?**
A: No. Provisioning synchronizes identity data; authentication verifies a login attempt.

**Q: Can a group be used for authorization before its sync is confirmed?**
A: Avoid assumptions. Verify group membership and sync freshness in the service before evaluating policy.

**Q: Why keep AD and IdP roles separate in the design?**
A: The directory/group source and federation/authentication provider can be different systems and have different responsibilities.
