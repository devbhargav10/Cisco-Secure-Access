# Module 2 — File Inspection and Content Analysis

**Status:** Prepared as the next lesson; not yet taught or completed.

## 1. Why file inspection exists

A file's name and extension are user-controlled metadata. Renaming `payload.exe` to `report.pdf` does not transform its bytes into a PDF. Security controls therefore need to identify the actual format, validate structure, extract inspectable content where supported, and pass useful content/context to the appropriate security engines.

File inspection is an enabling capability. It is not identical to DLP or malware analysis:

| Capability | Primary question | Typical output |
|---|---|---|
| File inspection / parsing | What is this file, and can its structure/content be examined? | Detected type, parse result, extracted text/objects, metadata |
| DLP | Does the content contain protected information, and is this action permitted? | Classification, policy match, allow/monitor/warn/block |
| Malware analysis | Is the file malicious or suspicious? | Reputation, static/dynamic verdict, indicators |
| Content disarm and reconstruction (CDR) | Can risky active content be removed while preserving usable content? | Sanitised file, if supported |

Do not assume every product tier, traffic path or file type supports every capability. Confirm current Cisco Secure Access documentation and tenant entitlements before designing enforcement.

## 2. File identification: extension, MIME type and signatures

- **Extension:** a filename suffix such as `.pdf`, `.docx` or `.zip`. Easy to change; weak evidence.
- **MIME/content type:** a label supplied by a client, application or server. Useful, but may be wrong or spoofed.
- **Magic bytes / file signature:** characteristic byte patterns near the beginning of many formats. Stronger evidence of format, but not proof that the whole file is valid or safe.
- **Structural parsing:** validates whether internal structures are coherent enough for a parser to interpret.

A robust conceptual inspection process compares signals rather than trusting one label. Polyglot files, malformed files, truncated transfers and deliberately deceptive containers can confuse simplistic identification.

## 3. Static inspection versus dynamic analysis

**Static inspection** examines bytes, metadata, structure, strings, macros, embedded objects and extracted content without executing the file. It is relatively fast, but cannot reliably reveal every behaviour.

**Dynamic analysis** executes a sample in a controlled environment and observes behaviour such as process creation, file writes, network activity and persistence attempts. It can reveal behaviour that static inspection misses, but requires isolation, time and careful handling.

A file parser does not automatically mean the file was detonated in a sandbox. A DLP match does not mean malware was found.

## 4. Containers, archives and nested content

A compressed archive may contain several files, and those files may themselves contain archives or embedded documents. Inspection depth is affected by product support and resource limits.

Important constraints to document and test:

- Maximum file size and archive expansion size.
- Maximum nesting depth and number of extracted members.
- Compression bombs and extreme expansion ratios.
- Unsupported archive or document formats.
- Password-protected or encrypted members.
- Corrupt, truncated or malformed containers.
- Timeouts and inspection resource limits.

If a nested member cannot be extracted, do not describe the archive as fully inspected. The security outcome depends on the product's configured handling of uninspectable content (for example, allow, monitor, block or another documented action). Never assume a universal fail-open or fail-closed default.

## 5. Document parsing, macros and OCR

Document inspection may involve extracting text, metadata, hyperlinks, embedded objects, scripts or macros. Scanned documents may contain images rather than selectable text; OCR can convert image text into machine-readable text where supported.

OCR is not perfect. Low resolution, handwriting, rotated pages, unusual fonts, language coverage and image quality can reduce accuracy. A successful file transfer or parse event is not proof that every visible word was classified.

## 6. Encrypted, password-protected and unsupported files

Encryption protects confidentiality but can also prevent content inspection when the inspection service does not possess an authorised decryption capability. Password-protected archives and encrypted documents may therefore be opaque to downstream DLP or malware engines.

Distinguish:
1. TLS encryption in transit — whether the traffic path is eligible for and configured for TLS inspection.
2. File-level encryption — whether the file payload itself is encrypted/password-protected.
3. Unsupported or malformed content — whether the parser can recognise and process the format.

These are different failure points. A TLS-decrypted session can still carry an encrypted ZIP file. Conversely, a supported PDF can remain uninspectable if the transfer path is not eligible for content inspection.

## 7. Conceptual inspection pipeline

This is a vendor-neutral conceptual model, not a claim about undocumented internal Cisco processing order.

```mermaid
flowchart TD
 A[User uploads or downloads a file] --> B[Eligible traffic path and policy scope]
 B --> C[Obtain file bytes]
 C --> D[Identify actual format]
 D --> E{Structure supported and valid?}
 E -->|No| X[Uninspectable handling per policy]
 E -->|Yes| F{Container or archive?}
 F -->|Yes| G[Extract supported members within limits]
 F -->|No| H[Parse file structure]
 G --> H
 H --> I[Extract text, metadata and embedded objects]
 I --> J[OCR if supported and needed]
 J --> K[Inspection results]
 K --> L[DLP classification and policy evaluation]
 K --> M[Malware inspection / reputation / sandbox path]
 L --> N[Policy action and event]
 M --> N
 X --> N
```

## 8. Enterprise example — ABC Corp

ABC Corp has 300 employees across Delhi and Mumbai, plus remote Windows users. HR employees handle personally identifiable information (PII), payroll spreadsheets and employee documents.

A user uploads a password-protected archive to an approved cloud storage destination:
1. Confirm the user's traffic is actually steered through the intended Secure Access inspection path.
2. Confirm the application, activity, identity and file size are in policy scope.
3. Determine whether TLS inspection is applicable and functioning for this path.
4. Identify the archive format and whether it is supported.
5. Establish whether the archive is encrypted and whether authorised inspection is possible.
6. Check the configured treatment for content that cannot be inspected.
7. Review DLP and malware events separately; absence of a DLP match is not a malware-clean verdict.
8. Test with a harmless known-positive DLP test document and a benign negative control in an authorised lab.

**Design principle:** Do not silently treat “not inspected” as “safe”. Make the uninspectable-content decision explicit, risk-based and documented.

## 9. Troubleshooting workflow

| Symptom | Checks |
|---|---|
| Renamed executable is treated as a document | Compare extension, MIME label and detected signature; inspect parser result |
| Archive produces no inner-file detections | Archive support, encryption, nesting depth, expansion limits, size and timeout |
| Scanned PDF does not trigger text DLP | OCR support, image quality, language and OCR/parse result |
| HTTPS upload is not inspected | Steering, policy scope, TLS inspection eligibility/configuration, certificate trust and bypass rules |
| DLP event exists but upload succeeds | Rule action, monitor vs block, policy precedence, enforcement point and event timing |
| Encrypted file has no content match | File-level encryption, password protection and documented uninspectable handling |
| Different users get different outcomes | Identity/group mapping, policy scope, device posture, location and traffic path |

Use a repeatable evidence chain: user and device → destination/application → activity → file metadata/type → inspection eligibility → parser result → DLP/malware verdict → configured action → observed outcome. Record timestamps and correlation identifiers where available.

## 10. Safe validation matrix

Use only benign, authorised test files and an approved test tenant.

| Test | What it validates |
|---|---|
| Correctly labelled ordinary PDF | Baseline format recognition and parsing |
| Text document with a synthetic test identifier | Content extraction and DLP test rule |
| Same file with a misleading extension | Whether actual type is distinguished from filename |
| Benign archive containing a test document | Supported archive extraction and nested inspection |
| Password-protected test archive | Encrypted-content handling |
| Image-only PDF with synthetic text | OCR coverage and limitations |
| Corrupt/truncated sample generated for parser robustness testing | Error and uninspectable handling |
| Oversized but harmless file within approved test limits | Size thresholds and timeout behaviour |

Do not use live malware or weaponised samples for this learning exercise.

## 11. Knowledge checks

1. Why is a file extension insufficient to establish file type?
2. What is the difference between signature identification and structural parsing?
3. Why can a TLS-inspected upload still contain an uninspectable file?
4. Explain the difference between static inspection and sandbox detonation.
5. What can prevent an archive's nested files from being inspected?
6. Why is “no DLP match” not equivalent to “malware-free”?
7. What evidence would you collect when a scanned PDF containing synthetic sensitive data is not blocked?
8. Why should policy explicitly define how uninspectable content is handled?

## 12. Completion criteria

Mark this module **completed** only after the lesson has been taught and the learner can explain the pipeline, distinguish DLP from malware analysis, reason about encrypted/nested files, and troubleshoot the validation matrix. Lab validation must be tracked separately from study completion.

## 13. Documentation and verification

Use the Cisco Secure Access Help Center as the authoritative starting point for product-specific capabilities, supported file types, limits, policy actions and current UI behaviour: https://docs.sse.cisco.com/

This module intentionally separates general file-security engineering concepts from product-specific claims. Add exact Cisco article links and access dates only after verifying the article and the tenant feature/version. Do not infer that a generic inspection concept is necessarily available in every Secure Access licence or traffic path.


## Additional architecture diagrams

### File inspection pipeline
```mermaid
flowchart TD
 A[File transfer enters eligible path] --> B[Identify: extension, MIME, signature]
 B --> C[Structural parser]
 C --> D{Can content be extracted?}
 D -->|No| X[Uninspectable handling per policy]
 D -->|Yes| E[Extract text, metadata, objects and archive members]
 E --> F[DLP classification]
 E --> G[Malware reputation / analysis]
 F --> H[Policy decision]
 G --> H
 H --> I[Allow / Monitor / Warn / Block]
```

### Encryption boundaries
```mermaid
flowchart LR
 A[HTTPS session] --> B{TLS inspection?}
 B -->|No| C[Payload remains opaque to intermediary]
 B -->|Yes| D[Transport payload visible]
 D --> E{File itself encrypted?}
 E -->|Yes| F[Inner content may remain opaque]
 E -->|No| G[Parser attempts supported extraction]
 G --> H{Format supported and valid?}
 H -->|No| I[Uninspectable handling]
 H -->|Yes| J[Content available to downstream engines]
```

### DLP detector concepts
```mermaid
flowchart TD
 A[Extracted content] --> B[Regex / keyword detectors]
 A --> C[Fingerprint comparison using indexed template]
 B --> D[Proximity and context checks]
 C --> E[Match evidence]
 D --> E
 E --> F[Identification]
 F --> G[Classification]
 G --> H[Policy scope and action]
```
