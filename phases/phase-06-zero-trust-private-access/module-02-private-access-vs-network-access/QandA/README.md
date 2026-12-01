# Lesson 2 — Private Application Access vs Traditional Network Access — Knowledge Check

1. What is the main security difference between broad network access and application-scoped Zero Trust Access?
   - **Answer guidance:** Network access can expose a wider set of reachable network destinations. Zero Trust Access is designed to authorize access to defined private resources based on configured identity, policy and connection requirements.

2. Does successful user authentication automatically grant access to an application?
   - **Answer guidance:** No. Authentication establishes identity. Access policy, endpoint requirements, connectivity and application-side authorization can still deny the request.

3. What does a Private Resource represent?
   - **Answer guidance:** A configured private destination, such as an application address and port, that can be referenced by access policy and supported connection methods.

4. What is the role of a Resource Connector Group in a client-based or browser-based Zero Trust design?
   - **Answer guidance:** It provides the connector-based path from Secure Access to associated private resources. It is not the same as an IPsec network tunnel group.

5. When might a traditional network tunnel be the more appropriate connection method?
   - **Answer guidance:** When the design requires broader network connectivity, branch-to-branch traffic, or traffic patterns supported by network tunnels rather than application-scoped connector access. Confirm supported methods for the use case.

6. What is the key difference between client-based and browser-based Zero Trust Access?
   - **Answer guidance:** Client-based access uses the Cisco Secure Client and supports any protocol for supported resources. Browser-based access is clientless, browser-only, uses a configured URL and is intended for compatible HTTP/HTTPS applications.

7. Why is browser-based access useful for contractors or BYOD users, and what trade-off should be considered?
   - **Answer guidance:** It avoids installing a client on the endpoint, but offers fewer endpoint posture options than client-based access and has browser-session constraints.

8. Why should an organization avoid describing Zero Trust Access as “the VPN replacement” without qualification?
   - **Answer guidance:** The connection methods serve different use cases. Private application access scopes access to configured resources, while VPN/network tunnel designs can provide broader network reachability. Choose based on protocol, resource, user and traffic requirements.

9. In the ABC Corp example, why should a remote HR employee reaching the HR Portal not automatically receive access to the Finance network?
   - **Answer guidance:** Access should be scoped to the HR private resource and approved identity group. Reachability to one application is not a justification for broad network access.

10. What evidence would you collect to prove that the intended access model is working?
    - **Answer guidance:** User/group identity, endpoint and connection method, Private Resource, matched rule/action, connector or tunnel path, service events and the application response.
