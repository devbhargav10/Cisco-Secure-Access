# ABC Corp — enterprise case study

Illustrative design, not a deployed customer environment.

Known lesson context:
- Approximately 300 employees.
- Delhi was named in the lesson brief; exact site count and other location details need confirmation.
- Private internal HR web application.
- Active Directory identity/group context in the learning scenario.
- Branch connectivity intended to use IPsec.
- Private HR access specifically uses the Resource Connector / private ZTNA path.
- Internet browsing is protected through SWG/proxy where traffic is steered.
- HR group should access HR portal; this does not grant access to unrelated private resources.

Goals: least privilege, separate internet and private-app paths, identity-aware access, visibility and testable operations. See HLD, LLD and flow diagrams.