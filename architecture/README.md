# Architecture Reference

This directory contains reusable logical designs and the ABC Corp worked example. Diagrams describe intended flows, not verified tenant configuration.

## Contents
- [ABC Corp case study](abc-corp/README.md)
- [Architecture overview](abc-corp/architecture-overview.md)
- [Validation plan](abc-corp/validation-plan.md)
- [Active Directory → Entra ID → Cisco Secure Access identity integration](identity/AD-Entra-Secure-Access-Integration.md)

## Architecture review checklist
- Identity source, IdP, provisioning and group ownership
- User/device context and access requirements
- Branch and remote traffic paths
- Routing, DNS, NAT, firewall and return path
- Internet steering and bypass requirements
- Private application definitions and connector placement
- Policy scope, precedence, exceptions and least privilege
- Logging, monitoring, incident ownership and retention
- Resilience, maintenance, rollback and change control

## Design principle
A diagram must identify the control plane, data plane, identity dependencies, enforcement points and evidence sources. Label assumptions and unresolved decisions rather than hiding them.
