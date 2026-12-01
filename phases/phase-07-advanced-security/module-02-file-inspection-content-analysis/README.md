# Module 2 — File Inspection and Content Analysis

**Not started — next module.**

Planned objectives: file type identification and magic bytes; static inspection vs dynamic malware analysis; archive and nested-file extraction; document parsing/OCR; encrypted, malformed, oversized and unsupported files; how file inspection supports DLP and malware controls without conflating their goals.

DLP asks: does this content contain sensitive information and is the action allowed? File inspection asks: what is this file really, can it be parsed, and what properties can engines evaluate?

```mermaid
flowchart TD
 F[File / stream] --> T[Type identification]
 T --> V[Structure validation]
 V --> E[Extract supported containers]
 E --> P[Parse document / text]
 P --> O[OCR where applicable]
 O --> C[Content available]
 C --> DLP[DLP classification]
 C --> MAL[Malware inspection]
 V --> U[Malformed / unsupported]
 E --> ENC[Encrypted / password protected]
 U --> SAFE[Configured safe handling]
 ENC --> SAFE
```

Outline only; detailed notes and QandA will be added as we teach the module.