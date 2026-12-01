# Authentication Q&A

**Q: Does successful authentication mean the user can open HR Portal?**
A: No. Authorization still evaluates group/resource policy, and the application can enforce additional permissions.

**Q: What do SAML and OIDC provide?**
A: Standards-based federation flows for conveying authenticated identity/claims. Details differ; configure according to Cisco and IdP documentation.

**Q: What is a common federation failure area?**
A: Trust/URL/certificate/claim mismatch, incorrect user mapping, time skew or IdP policy. Gather sign-in and service logs before modifying settings.
