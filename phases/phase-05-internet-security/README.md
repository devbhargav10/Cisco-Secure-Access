# Phase 5 — Internet Security

**Status: Learning completed.** This records study completion, not live tenant verification.

## Purpose

Understand how Cisco Secure Access protects users accessing public internet destinations. The phase focuses on the traffic path first, then inspection and policy enforcement, and finally evidence from events and reports.

## ABC Corp context

- Delhi and Mumbai branch offices.
- On-premises Active Directory and Microsoft Entra ID.
- Approximately 100 remote Windows laptop users.
- Cisco Secure Access provides cloud-delivered internet security.
- Branch and remote-user traffic must follow the intended security path.

## Curriculum

1. [SWG architecture](module-01-secure-web-gateway/README.md)
2. [Traffic steering and PAC files](module-02-traffic-steering-and-pac-files/README.md)
3. [DNS security](module-03-dns-security/README.md)
4. [TLS/SSL inspection](module-04-tls-inspection/README.md)
5. [Internet access rules and policy evaluation](module-05-internet-access-rules/README.md)
6. [Threat protection and malware inspection](module-06-threat-protection-and-malware-inspection/README.md)
7. [File inspection and data protection](module-07-file-inspection-and-data-protection/README.md)
8. [Internet security monitoring and troubleshooting](module-08-monitoring-and-troubleshooting/README.md)
9. [Enterprise deployment and final assessment](module-09-enterprise-deployment-and-assessment/README.md)

## Core engineering sequence

1. Is the user's traffic reaching Secure Access?
2. Is the intended security service applied to that traffic?
3. Is TLS decryption required, configured, and trusted?
4. Does the correct policy match the user, destination, and activity?
5. What do events and reports show?
6. Can the result be reproduced and validated?

A tunnel being UP does not prove that all intended internet traffic is traversing SWG. A PAC file does not automatically steer every Windows application. DNS-layer protection and web-layer inspection complement one another but are not interchangeable.

## Completion evidence

A learner should be able to explain SWG, compare steering methods, distinguish DNS security from SWG, explain certificate trust during TLS inspection, reason about internet rule matching, and troubleshoot using traffic-path evidence and logs.
