# Repository Depth Map

This file explains where to find information without duplicating the phase lessons.

```mermaid
flowchart TD
  Root[Repository entry point] --> Roadmap[Course roadmap]
  Root --> Fundamentals[Fundamentals and terminology]
  Root --> Phases[phases/ learning modules]
  Root --> Architecture[Architecture reference]
  Root --> Case[ABC Corp case study]
  Root --> Course[Course material and checklists]
  Root --> Sources[Sources and verification policy]
  Phases --> QA[Phase/module QandA]
  Phases --> Troubleshooting[Phase/module troubleshooting]
  Architecture --> Diagrams[Logical flows and design decisions]
  Case --> Validation[Validation plan and evidence]
```

## Directory responsibilities
- `phases/`: the canonical, ordered course content. Each phase has one descriptive kebab-case folder, a phase README, module READMEs and phase-level QandA/troubleshooting indexes. Module-specific QandA/troubleshooting belongs beside the relevant module.
- `fundamentals/`: cross-cutting terminology and foundational mental models.
- `architecture/`: reusable architecture patterns, diagrams, design assumptions and the ABC Corp worked example.
- `course-material/`: consolidated study notes, checklists and reusable learning aids.
- Root Markdown files: navigation, roadmap, glossary, evidence rules and progress summary.

## Suggested reading order
1. `README.md`
2. `COURSE-ROADMAP.md`
3. `fundamentals/README.md`
4. The relevant phase and module
5. `architecture/README.md` and the ABC Corp case study
6. `course-material/engineering-checklists.md`
7. `SOURCES.md` before treating product-specific details as current implementation guidance
