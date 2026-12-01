# Phase 4 — QandA

**Q: A user authenticates successfully but gets access they should not have. What do you inspect?**  
A: Group membership, overlapping groups, provisioning freshness, policy scope/precedence and resource mapping. Authentication success does not prove correct authorisation.

**Q: Should an identity always be deleted immediately to revoke access?**  
A: Follow the lifecycle process: disable/revoke as appropriate, revoke active sessions where supported, preserve audit evidence, and verify provisioning sync. Do not destroy evidence or bypass governance.