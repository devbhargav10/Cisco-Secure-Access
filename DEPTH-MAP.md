# Repository Depth Map

This file explains where to find information without duplicating the phase lessons.

```mermaid
flowchart TD
 Root[Repository entry point] --> Roadmap[Course roadmap]
 Root --> Fundamentals[Fundamentals and terminology]
 Root --> Phases[phases/ canonical learning content]
 Root --> Architecture[Architecture reference]
 Root --> Case[ABC Corp case study]
 Root --> Course[Cross-phase course material]
 Root --> Sources[Sources and verification policy]
 Phases --> QA[Phase/module Q&A]
 Phases --> Troubleshooting[Phase/module troubleshooting]
 Architecture --> Diagrams[Logical flows and design decisions]
 Case --> Validation[Validation plan and evidence]
```

## Directory responsibilities

- `phases/`: the single canonical home for ordered course content. Each phase uses a lowercase kebab-case folder such as `phase-07-advanced-security/`.
- `fundamentals/`: cross-cutting terminology and foundational mental models.
- `architecture/`: reusable architecture patterns, diagrams, design assumptions and the ABC Corp worked example.
- `course-material/`: concise cross-phase summaries, checklists and reusable learning aids. Detailed module lessons belong in `phases/`.
- Root Markdown files: navigation, roadmap, glossary, evidence rules and progress summary.

## Phase 7 — Advanced Security

All Phase 7 lessons, module Q&A, module troubleshooting and phase-level references live in [`phases/phase-07-advanced-security/`](phases/phase-07-advanced-security/README.md). Do not add a second Phase 7 directory elsewhere.

## Suggested reading order

1. `README.md`
2. `COURSE-ROADMAP.md`
3. `fundamentals/README.md`
4. The relevant phase and module
5. `architecture/README.md` and the ABC Corp case study
6. `course-material/engineering-checklists.md`
7. `SOURCES.md` before treating product-specific details as current implementation guidance
