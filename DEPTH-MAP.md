# Repository Depth Map

This file explains where to find information without duplicating the phase lessons.

```mermaid
flowchart TD
  Root[Repository entry point] --> Roadmap[Course roadmap]
  Root --> Fundamentals[Fundamentals and terminology]
  Root --> Phases[phases/ learning modules]
  Root --> Architecture[Architecture reference]
  Root --> Case[ABC Corp case study]
  Root --> Identity[AD to Entra to Secure Access identity design]
  Root --> Course[Course material and checklists]
  Root --> Sources[Sources and verification policy]
  Phases --> QA[Phase/module QandA]
  Phases --> Troubleshooting[Phase/module troubleshooting]
  Architecture --> Diagrams[Logical flows and design decisions]
  Case --> Validation[Validation plan and evidence]
  Identity --> Provisioning[Directory sync, SCIM and SAML separation]
```

## Directory responsibilities
- `phases/`: the canonical, ordered course content. Each phase has one descriptive kebab-case folder, a phase README, module READMEs and phase-level QandA/troubleshooting indexes. Module-specific QandA/troubleshooting belongs beside the relevant module.
- `fundamentals/`: cross-cutting terminology and foundational mental models.
- `architecture/`: reusable architecture patterns, diagrams, design assumptions and the ABC Corp worked example.
- `architecture/identity/`: cross-platform identity designs such as AD-to-Entra synchronization, SCIM provisioning, SSO and identity matching.
- `course-material/`: consolidated study notes, checklists and reusable learning aids.
- Root Markdown files: navigation, roadmap, glossary, evidence rules and progress summary.
- Phase-level cross-module guides: relationships between controls, shared traffic/data paths, integrated scenarios and multi-control troubleshooting. These guides complement rather than replace module lessons.

## Suggested reading order
1. `README.md`
2. `COURSE-ROADMAP.md`
3. `fundamentals/README.md`
4. The relevant phase and module
5. Phase cross-module integration guide where available
6. `architecture/README.md`, the ABC Corp case study and relevant identity designs
7. `course-material/engineering-checklists.md`
8. `SOURCES.md` before treating product-specific details as current implementation guidance
