# Lesson 4 — Private Application Traffic Flow: DNS, Routing, Ports and Connection Path — Knowledge Check

1. What is the difference between authentication, authorization, connectivity and application authorization?
   - **Answer guidance:** They are separate stages; success at one does not guarantee success at the others.

2. What is the role of a Private Resource?
   - **Answer guidance:** It defines the private destination that users need to access.

3. What does a Resource Connector do?
   - **Answer guidance:** It provides a supported connectivity path from Secure Access to designated private resources.

4. Why use a Connector Group?
   - **Answer guidance:** It organizes connectors and assigned resources and supports capacity and resilience planning.

5. Why can a connector be healthy while the application is unavailable?
   - **Answer guidance:** The connector may be online but lack DNS, routing, firewall access or a healthy application listener.

6. When is browser-based access appropriate?
   - **Answer guidance:** For compatible HTTP/HTTPS applications when browser access is enabled and the remote-access URL and policies are configured.

7. Why does rule order matter?
   - **Answer guidance:** A broad rule can match before a more specific rule, depending on policy evaluation semantics.

8. Why is SCIM not sufficient as the only leaver control?
   - **Answer guidance:** Provisioning can be delayed and existing sessions may remain active; immediate containment and session revocation are needed.
