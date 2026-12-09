# Module 2 — File Inspection troubleshooting

## Decision tree
```mermaid
flowchart TD
 A[File not inspected or detected] --> B{Traffic reaches inspection path?}
 B -->|No| C[Check PAC, tunnel, routing, proxy and bypass]
 B -->|Yes| D{Supported activity and file type?}
 D -->|No| E[Confirm application, protocol, extension and actual format support]
 D -->|Yes| F{Can content be parsed?}
 F -->|No| G[Check corruption, encryption, password, size, archive depth and timeout]
 F -->|Yes| H{Detector matched?}
 H -->|No| I[Review extracted text, OCR, regex, proximity, fingerprint and labels]
 H -->|Yes| J{Policy action enforced?}
 J -->|No| K[Check scope, precedence, exclusions and Monitor/Allow action]
 J -->|Yes| L[Correlate event and enforcement evidence]
```

## Investigation checklist
1. Prove the user's traffic or cloud activity traverses the intended inspection service.
2. Confirm the app, activity, protocol and file type are supported.
3. Compare extension, MIME type, magic bytes and parser result.
4. Check file size, archive expansion, nesting depth, member count and timeout.
5. Separate TLS decryption from file-level encryption/password protection.
6. Check whether text, metadata, macros, embedded objects and OCR output were extracted.
7. Verify the detector: regex, keywords, proximity, fingerprint/indexed template or label.
8. Confirm identification/classification, rule scope, precedence and action.
9. Correlate user/device, timestamp, destination, file hash/type/size, inspection result and event ID.

## Common symptoms
- **Renamed file bypasses a type rule:** validate actual signature and structural parsing; do not rely only on extension.
- **Encrypted archive appears clean:** determine whether inner members were actually extracted. Opaque content is not a clean verdict.
- **Regex matches too much:** test boundaries, anchors, context and proximity; use benign positive/negative test data.
- **Fingerprint match is missing:** check whether reference content was correctly indexed and whether the inspected content is sufficiently similar and supported.
- **DLP event exists but upload succeeds:** distinguish detection from enforcement; check Monitor/Allow, policy scope, precedence and supported transaction path.

Use synthetic test files and harmless sample identifiers. Do not upload real employee or customer records to public scanners.
