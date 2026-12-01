# Lesson 3 — Resource Connectors and Connector Groups — Knowledge Check

1. What is a Resource Connector?
   - **Answer guidance:** A lightweight virtual machine deployed in the organization's environment that connects Zero Trust Access traffic to private resources.

2. Why does Cisco recommend deploying connectors in groups?
   - **Answer guidance:** Groups support resilience, load balancing and scalability. Plan groups around the location or security zone containing the private resources.

3. Should one connector group normally serve private resources spread across unrelated locations?
   - **Answer guidance:** Cisco guidance generally recommends a connector group for each data center, branch office or security zone containing private resources. A single group serving resources across multiple locations is not recommended.

4. What is the difference between a Resource Connector Group and a Network Tunnel Group?
   - **Answer guidance:** Connector groups provide Zero Trust Access connectivity to private resources. Network tunnel groups can route traffic to private destinations and internet destinations, and support other network connectivity use cases.

5. What does a healthy connector status prove, and what does it not prove?
   - **Answer guidance:** It is evidence about connector service health, not proof that a specific resource's DNS, route, firewall, port, listener or application authorization is healthy.

6. Which dependencies should be checked when a connector cannot reach a private application?
   - **Answer guidance:** Connector host health, assigned group/resource association, internal DNS resolution, routing, firewall rules, destination port and application listener.

7. Why is capacity planning part of connector group design?
   - **Answer guidance:** Connector groups carry traffic for associated resources. Size and distribute connectors based on expected concurrent load, throughput, resilience and the vendor's current capacity guidance.

8. What version checks should be performed before deploying or upgrading connectors?
   - **Answer guidance:** Confirm supported versions for the chosen virtualization/cloud platform and review the current Resource Connector release notes and requirements.

9. What is the ABC Corp troubleshooting path if HR users authenticate but cannot reach the HR Portal on TCP port 443?
   - **Answer guidance:** Confirm HR group and rule match, Private Resource address/port, assigned connector group, connector health, DNS, route, firewall and TCP listener, then inspect application logs.

10. What evidence should be captured during a connector incident?
    - **Answer guidance:** Timestamp, connector/group and resource identifiers, user/source, DNS result, route and firewall evidence, destination port test, Secure Access event and application response.
