# Network Prerequisites Q&A

**Q: Why check CIDR overlap?**
A: Ambiguous/overlapping routes can make destinations unreachable or route traffic unexpectedly.

**Q: Why check return routing?**
A: A forward path without a valid response path can produce asymmetric or failed sessions.

**Q: What does tunnel up prove?**
A: It proves limited tunnel state, not end-to-end application reachability or policy success.
