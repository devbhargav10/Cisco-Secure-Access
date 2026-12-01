# Cisco Secure Access — Learning & Architecture Repository

A structured, evolving reference for the Cisco Secure Access learning programme, practical design work, troubleshooting, and the ABC Corp enterprise case study.

> **Learning status (1 December 2026):** Phases 1–6 completed; Phase 7 in progress. Phase 7 Module 1 — Data Loss Prevention (DLP) completed. Module 2 — File Inspection and Content Analysis is next. Completion records describe learning coverage, not proof that every feature has been deployed in a production environment.

## Start here

- [Course roadmap](COURSE-ROADMAP.md)
- [Depth map](DEPTH-MAP.md)
- [Cisco Secure Access fundamentals](fundamentals/README.md)
- [Architecture index](architecture/README.md)
- [ABC Corp case study](architecture/abc-corp/README.md)
- [Glossary](GLOSSARY.md)
- [Sources and citation policy](SOURCES.md)
- [Learning progress](LEARNING-PROGRESS.md)

## Repository conventions

- `phases/phase-XX-name/` is the phase-level folder.
- Each phase contains `module-XX-name/` folders.
- Every phase has a `QandA/` folder and a `troubleshooting/` folder.
- Use Mermaid for editable architecture, sequence, flow, and troubleshooting diagrams.
- Each technical topic should distinguish **documented product behaviour**, **general security principles**, **design recommendations**, and **items to validate in the tenant/lab**.
- Record the source URL and access/update date for product-specific claims. Cisco UI labels and capabilities can change.

## Important learning guardrails

This repository is a learning and design reference, not a substitute for current Cisco documentation or a change-controlled production design. Validate feature availability, licensing, traffic paths, supported file types, limits, and remediation actions against the tenant's current release and official documentation before implementation.

The ABC Corp scenario is a worked example for learning. Its assumptions are explicitly documented and should be adapted before real deployment.
