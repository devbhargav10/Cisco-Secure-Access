# Module 7 — File Inspection and Data Protection — Troubleshooting

## Investigation sequence
1. Confirm the upload/download/share activity and the inspection path.
2. Compare filename extension, MIME type and actual file signature where available.
3. Check file size, archive nesting/member limits, encryption and parser support.
4. Verify content extraction/OCR and detector/classification evidence.
5. Confirm the DLP rule, action and actual enforcement result.

## Decision tree
```mermaid
flowchart TD
 A[File not detected or blocked] --> B{Eligible traffic or SaaS API path?}
 B -->|No| C[Check steering, tenant authorization and app coverage]
 B -->|Yes| D{File content supported and extractable?}
 D -->|No| E[Check encryption, password, type, size and archive limits]
 D -->|Yes| F[Review extracted content and detector]
 F --> G{Classification or label matched?}
 G -->|No| H[Test detector, OCR, regex, fingerprint and label]
 G -->|Yes| I[Check rule scope and Monitor/Block action]
 I --> J[Verify event and enforcement evidence]
```

## Do not mislabel uninspected content
If the service cannot decrypt or parse a file, record it as uninspected/unsupported according to the product's event semantics. Do not describe it as clean.
