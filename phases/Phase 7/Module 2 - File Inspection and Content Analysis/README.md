# Module 2 — File Inspection and Content Analysis

<badge-placeholder>

**Learning status:** Completed study (3 December 2026)  
**Evidence level:** Studied; no tenant-verification claim is made here.

## 1. Why file inspection exists

File inspection determines what a file actually contains and whether its structure and contents can be safely understood. It supports security controls such as DLP and malware analysis, but it is not identical to either one.

A filename or extension is only a hint. A file named `report.pdf` may not contain a valid PDF, and a file with a harmless-looking extension may contain a different file type or embedded content.

## 2. Inspection pipeline

1. **Acquire the object** from the relevant upload, download, cloud-storage or collaboration workflow.
2. **Identify the actual type** using signatures/magic bytes and structural characteristics, not only the extension or MIME label.
3. **Validate structure** to determine whether the object is well-formed, malformed, truncated or suspicious.
4. **Extract content** such as text, metadata, archive members, embedded objects and supported document structures.
5. **Apply deeper parsing** where supported, including OCR for text embedded in images.
6. **Pass extracted evidence** to the appropriate security engine: DLP for sensitive-data detection and malware analysis for malicious-content detection.
7. **Apply policy** according to the configured action and inspection result; retain logs and evidence for investigation.

## 3. File signatures and magic bytes

Examples discussed in the lesson:

| Format | Example signature |
|---|---|
| PDF | `%PDF-` |
| PNG | PNG signature beginning `89 50 4E 47` |
| ZIP | `PK` signature family |
| Windows PE executable | `MZ` |
| JPEG | `FF D8 FF` |

These are identification clues, not a complete security verdict. A valid signature does not prove a file is benign; a mismatch between extension and content is a reason for further inspection.

## 4. Analysis methods

- **Static analysis:** examines file structure, metadata, strings, scripts and other properties without executing the file.
- **Dynamic analysis:** observes behaviour in a controlled execution environment, such as a sandbox. This is useful for behaviour that cannot be determined from static inspection alone.
- **Archive inspection:** examines archive members and, where supported, nested archives. Depth, size and resource limits matter.
- **Document parsing and OCR:** extracts text from supported document structures and images. OCR quality and supported formats can limit detection.
- **Encrypted or password-protected files:** content may not be inspectable unless the security product can obtain or otherwise access the plaintext. Treat an uninspectable file as an explicit policy decision, not as a clean verdict.

## 5. Distinguish the security functions

| Function | Main question |
|---|---|
| File identification/inspection | What type of object is this, and can its contents be parsed? |
| DLP | Does the content contain protected or sensitive information? |
| Malware protection | Is the object malicious or suspicious? |
| Policy enforcement | What should happen to the object based on the verdict and policy? |

## 6. ABC Corp scenario

ABC Corp employees exchange HR documents and archives. An employee uploads `employees.zip`, which contains nested documents. The security workflow should not trust the ZIP extension alone: identify the archive, inspect supported members, extract readable content, and evaluate the content with the relevant DLP and malware controls. If a member is encrypted, unsupported or exceeds inspection limits, record that limitation and apply the configured fail-open/fail-closed or alternate handling policy. Do not describe an uninspected member as clean.

## 7. Proximity, indexing templates, regex, identification and classification

- **Proximity:** a contextual matching technique that considers how close related terms or data elements are to one another. For example, a keyword such as “confidential” occurring near an employee identifier can be stronger evidence than either term appearing alone. Exact syntax and supported distance controls depend on the product feature.
- **Indexing template:** a template/reference configuration used to prepare or identify indexed content for matching, such as protected source documents or fingerprints. It helps a detection system compare content against known indexed material. It is not simply a list of keywords.
- **Regular expression (regex):** a pattern language for matching character sequences. It can identify structured formats such as employee IDs, account-like strings or custom identifiers. Regex needs careful anchoring, boundaries and testing to avoid false positives and overly broad matches.
- **Identification:** recognizing that a file, data element or pattern belongs to a particular type or known category (for example, recognizing an employee-ID pattern).
- **Classification:** assigning a sensitivity or handling category to identified content (for example, Public, Internal, Confidential or Restricted). Identification detects what the data is; classification determines how it should be treated.

## 8. Troubleshooting checklist

- Confirm the traffic or application path actually traverses the intended inspection service.
- Confirm the file type and content are supported.
- Compare extension, MIME type and actual signature.
- Check archive depth, file size, extraction and parsing limits.
- Check encryption/password protection and OCR limitations.
- Review the matched detection condition and its false-positive/false-negative risk.
- Verify policy scope, precedence and enforcement action.
- Correlate the user, application, file, event and timestamp in available logs.

## 9. Knowledge check

1. Why is extension-only identification insufficient?
2. What is the difference between static and dynamic analysis?
3. Why should an encrypted archive not automatically be treated as clean?
4. Explain the difference between identification and classification.
5. When could proximity matching reduce false positives compared with a single keyword?
6. How do file inspection, DLP and malware protection complement one another?

## 10. Evidence and product validation

The concepts above are study notes. Validate exact supported file types, limits, policy behaviour, UI labels and enforcement semantics against the current Cisco Secure Access documentation and the authorized tenant before using them in production.


## Additional detector architecture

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
