# Sources, Evidence and Citation Policy

Use current Cisco documentation as the authority for product-specific behaviour. These links are starting points, not a substitute for checking current page content, feature availability, release notes, licensing and tenant configuration.

## Official Cisco Secure Access documentation

- [Cisco Secure Access Help Center](https://securitydocs.cisco.com/secure-access-sub-landing-page) — documentation index for onboarding, users/groups, policies, traffic steering, DNS, reports and operations.
- [Cisco Secure Access Help](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp.html) — administration and configuration guidance.
- [Quickstarts](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/get-started-secure-access-intro/quickstarts.html) — onboarding sequence and prerequisites.
- [Network Connections](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/manage-network-infrastructure-intro/manage-network-connections.html) — comparison of network tunnels and Resource Connector Groups, including their supported traffic destinations and connection types.
- [Manage Resource Connectors and Connector Groups](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/resource-connectors-groups-intro/manage_resource_connectors_and_connector_groups.html) — deployment, grouping, prerequisites, capacity and connectivity requirements.
- [Troubleshoot Resource Connectors and Connector Groups](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/resource-connectors-groups-intro/troubleshoot_resource_connectors_and_connector_groups.html) — connector diagnostics and troubleshooting.
- [Maintain and Monitor Resource Connectors and Connector Groups](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/resource-connectors-groups-intro/maintain_and_monitor_resource_connectors_and_connector_groups.html) — group and connector status, diagnostics and operational monitoring.
- [Manage Connections to Private Destinations](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/connections-private-destinations-intro/manage_connections_to_private_destinations.html) — includes browser-based Zero Trust Access configuration for private resources.
- [Get Started with Private Access Rules](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/private-access-rules-intro/get_started_with_private_access_rules.html) — private access rule planning, components and rule-order considerations.
- [Cisco Secure Access support and documentation series](https://www.cisco.com/c/en/us/support/security/secure-access/series.html) — configuration guides, release information and support articles.
- [Cisco Secure Access data sheet](https://www.cisco.com/c/en/us/products/collateral/security/secure-access/secure-access-ds.html) — product-level capability overview.

## Source hierarchy

1. Current Cisco Secure Access official documentation and release notes.
2. Cisco Developer documentation and API references for integration details.
3. Cisco-supported configuration guides, advisories and support articles.
4. Reproducible observations from an authorized tenant or lab.
5. Standards and reputable technical references for general security concepts.

## Recording a source

For each product-specific claim, record the page/document title, full URL, access date, product area, relevant version or feature, what the source supports, and any tenant-specific item still requiring validation.

## Evidence labels

- **Documented:** stated in an authoritative source.
- **Observed:** seen in a tenant or lab; include date and evidence reference.
- **Practiced:** exercised in a lab or simulation.
- **Inferred:** reasoned from available facts, but not directly confirmed.
- **Proposed:** recommended design awaiting approval or validation.

Do not turn an inference into a product guarantee. Do not present illustrative ABC Corp values as real environment data. Screenshots, event exports and configuration evidence must be sanitized before inclusion. Never commit API secrets, passwords, tokens, private keys, customer identifiers or sensitive network details.

## Product currency

Cisco Secure Access interfaces, supported platforms, file types, licensing, limits and configuration options can change. Re-check current documentation before implementation. Record the access date when a source is used. If a source conflicts with a tenant observation, record the discrepancy rather than silently choosing one.
