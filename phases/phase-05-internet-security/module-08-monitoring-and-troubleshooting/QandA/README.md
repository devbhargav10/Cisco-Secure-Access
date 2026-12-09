# Module 8 — Internet Security Monitoring and Troubleshooting — Knowledge Check

1. **What are the three main stages of web-security troubleshooting?**
   - Prove the traffic path, verify inspection/policy enforcement, then correlate event and endpoint evidence.
2. **Which fields help correlate an unexpected web event?**
   - Timestamp, user/group, device/source, destination/URL, protocol, action, matched rule/profile and event identifier.
3. **Why is a policy event not enough to prove a user saw a block page?**
   - Event generation and user-visible enforcement are separate observations; verify action and client outcome.
4. **A user reports intermittent access. What should be compared?**
   - Successful and failed timestamps, source networks, DNS answers, steering method, policy matches, TLS state and service health.
5. **Why should endpoint commands be paired with service-side evidence?**
   - Local DNS/proxy/connectivity tests reveal endpoint state but do not prove the request reached Secure Access or which rule handled it.
6. **What makes a useful incident record?**
   - Reproduction steps, timestamps, identity, traffic path, policy result, event IDs, network evidence, root cause, remediation and retest.
