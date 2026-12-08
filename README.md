# Cisco Secure Access | Learning, Architecture and Engineering Reference

A structured learning and engineering portfolio connecting Cisco Secure Access concepts to traffic flows, identity and access decisions, enterprise architecture, validation and troubleshooting.

> **Learning status (8 December 2026):** Phases 1–6 have completed learning coverage. Phase 7 is in progress; Modules 1–5 are completed for study (5/8). Modules 6–8 and Phases 8–11 remain to be studied. This is a learning record, not proof of production deployment.

## Start here

- [Course roadmap](COURSE-ROADMAP.md)
- [Repository depth map](DEPTH-MAP.md)
- [Learning progress](LEARNING-PROGRESS.md)
- [Course phases](phases/README.md)
- [Phase 7 — Advanced Security](phases/phase-07-advanced-security/README.md)
- [Fundamentals](fundamentals/README.md)
- [Architecture index](architecture/README.md)
- [ABC Corp case study](architecture/abc-corp/README.md)
- [Glossary](GLOSSARY.md)
- [Sources and verification policy](SOURCES.md)
- [Engineering checklists](course-material/engineering-checklists.md)
- [Consolidated cross-phase notes](course-material/learning-notes-from-session.md)

## Repository conventions

- `phases/` is the only canonical home for ordered course phases.
- Use the existing lowercase kebab-case convention: `phases/phase-NN-topic/`.
- Keep each phase's `QandA/` and `troubleshooting/` inside its phase folder; keep module-specific equivalents beside the module.
- Do not create parallel phase trees at the repository root or duplicate a phase under another naming convention.
- Use Mermaid for editable architecture, sequence, decision and troubleshooting diagrams.
- Record source URLs and access dates for product-specific claims.
- Use the ABC Corp scenario as an illustrative design only. Clearly label assumptions.
- Distinguish documented product behaviour, general security principles, design recommendations and items requiring tenant/lab validation.

## Evidence labels

- **Studied:** covered in lesson notes or course material.
- **Practiced:** worked through a lab, simulation or repeatable exercise.
- **Tenant-verified:** observed in an authorised Cisco Secure Access tenant with timestamped evidence.
- **Proposed:** design recommendation not yet implemented or verified.

Do not describe a feature as tenant-verified unless there is direct evidence.
