# Module 2 — File Inspection and Content Analysis

**Status: Completed study — 8 December 2026.**  
This module builds on DLP. File inspection determines what a file actually contains and whether it can be parsed; DLP decides whether sensitive content violates a policy; malware analysis evaluates maliciousness.

## 1. Why file inspection matters
A filename and extension are labels, not proof of content. Renaming an executable to `report.pdf` does not change its bytes. Inspection combines file identification, structural parsing, extraction and downstream security analysis.

| Capability | Main question | Typical result |
|---|---|---|
| File identification | What format is this really? | Detected type / signature |
| Parsing and extraction | Can the structure and contents be read? | Text, metadata, objects, macros, archive members |
| DLP | Is protected information present and is this action permitted? | Classification and policy action |
| Malware analysis | Is the file malicious or suspicious? | Reputation, static/dynamic verdict, indicators |
| CDR | Can risky active content be removed while retaining usable content? | Sanitised file, when supported |

These are separate stages. A file being identified or parsed does not mean it was malware-scanned or DLP-classified.

## 2. File identification: extension, MIME, signature and structure
- **Extension:** suffix such as `.pdf`, `.docx` or `.zip`; easy to rename and weak evidence.
- **MIME/content type:** metadata supplied by a client or application; useful but can be incorrect or spoofed.
- **Magic bytes / file signature:** characteristic bytes used to recognise many formats; stronger than extension but not proof that the whole file is valid or safe.
- **Structural parsing:** validates whether the internal structure is coherent enough for a parser to process.
- **Identification:** the combined determination of the actual file type using available signals.

Polyglot, malformed, truncated and deliberately deceptive files can challenge simplistic detection. Do not rely on one indicator.

## 3. Static inspection and dynamic analysis
**Static inspection** examines bytes, metadata, structures, strings, macros, embedded objects and extracted content without executing the sample. It is comparatively fast but cannot reveal every runtime behaviour.

**Dynamic analysis** executes a sample in a controlled, isolated environment and observes behaviour such as process creation, file writes, registry or persistence changes, and network activity. It can expose behaviours invisible to static inspection but requires time and safe detonation infrastructure.

A parser is not a sandbox. A DLP match is not a malware verdict.

## 4. Archives, nested files and inspection limits
Archives may contain multiple files and nested archives. Inspection can be limited by:
- Maximum file size, extracted size and expansion ratio.
- Maximum nesting depth and number of members.
- Unsupported formats, corruption, truncation or parser errors.
- Password-protected or encrypted members.
- Timeouts and resource limits.

A password-protected archive may be visible as an archive while its inner files remain opaque. Never claim that every member was inspected unless the product provides evidence. The handling of uninspectable files (allow, monitor, block or another outcome) depends on the specific product and policy; do not assume a universal fail-open or fail-closed default.

## 5. Documents, macros, embedded objects and OCR
Document inspection may extract text, metadata, hyperlinks, macros, scripts and embedded objects. Scanned documents may contain images rather than selectable text; OCR can convert image text into searchable text where supported. OCR accuracy depends on image quality, language, orientation, font and handwriting. A successful parse does not prove every visible word was recognised.

## 6. Three different encryption boundaries
1. **TLS encryption in transit:** the HTTPS session payload is encrypted. Content inspection requires an authorised and correctly configured decryption path, subject to exclusions and product support.
2. **File-level encryption:** the file or archive itself is encrypted/password-protected. TLS decryption does not automatically decrypt the file.
3. **Unsupported or malformed content:** the content may be readable at the transport layer but not understood by the parser.

These are independent failure points. Check each one separately.

## 7. DLP terminology: proximity, indexing templates, regex, identification and classification
These concepts help DLP recognise sensitive content; they are related but not interchangeable.

- **Regex (regular expression):** a pattern language used to match text formats. Example: a deliberately simplified employee-ID pattern such as `EMP-[0-9]{6}`. Real production patterns need validation, boundaries, exclusions and test data to reduce false positives.
- **Proximity:** a contextual condition that checks whether two or more terms or patterns occur within a defined distance of one another. For example, a word such as `account` near a number pattern may be stronger evidence of a financial record than either match alone. Exact distance units and supported syntax depend on the DLP engine.
- **Indexing template:** a structured definition used to prepare/index known sensitive source data so later content can be compared against it. In document fingerprinting, the indexed reference helps recognise matching or substantially related content in inspected files. It is not simply a filename list and is not the same as a regex.
- **Identification:** detecting what a piece of content or file is, using one or more signals such as patterns, keywords, proximity, fingerprints or labels.
- **Classification:** assigning the identified content to a meaningful sensitivity category, such as confidential, personal data, financial data or a configured business classification. Classification can then drive policy.

### Cisco DLP identifier implementation notes

Cisco's current **Built-in Data Identifiers** documentation describes pattern matching, Bloom filters, dictionaries with proximity terms and machine-learning identifiers for some unstructured sensitive-data categories. Built-in identifiers are incorporated into Data Classifications, which are then selected in DLP rules; they are not simply attached directly to a rule.

For custom identifiers, Cisco documents:
- Terms and regular-expression patterns as matching inputs.
- Threshold and unique-threshold values to control how many occurrences are required.
- Proximity keywords to add context and reduce false positives.
- OCR-extracted text matching when OCR scanning is configured and the file/workflow is supported.
- A built-in regular expression for a built-in identifier is not necessarily editable; custom identifiers are the place to define your own patterns.

**Proximity-distance caveat:** Cisco's DLP policy best-practices page describes a 10-term proximity example, while the Built-in Data Identifiers page updated 23 November 2026 describes custom identifier proximity within 20 terms. Do not hardcode one universal distance for every identifier type. Follow the current documentation and the specific UI/workflow used by the tenant.

**Indexing-template caveat:** In these learning notes, *indexing template* means the reference structure used to prepare known sensitive source data for fingerprint/index comparison. Do not assume that this phrase is a current Secure Access UI control or that every tenant/package exposes the same fingerprint workflow; confirm the exact product feature before designing around it.

### Custom identifier design limits and matching behavior

Cisco's current Built-in Data Identifiers guide describes up to 100 terms and up to 10 regular-expression patterns in a custom identifier; each regex pattern must be 3–1,000 characters. It also documents threshold and unique-threshold controls. A default threshold of 1 means one qualifying occurrence can trigger; increasing it requires more occurrences and can reduce false positives.

The same guide notes word-boundary behavior for custom identifiers: a match may not trigger when an alphanumeric character is directly adjacent to the matched value. Test realistic positive and negative samples, including punctuation, prefixes/suffixes and multilingual/OCR text where relevant.

### How the concepts fit together
```mermaid
flowchart TD
 A[File / content enters inspection path] --> B[Identify actual file and extract readable content]
 B --> C[Apply detectors: regex, keywords, proximity, fingerprint / indexed template, labels]
 C --> D[Evaluate confidence and classification]
 D --> E[Evaluate identity, destination, activity and policy scope]
 E --> F[Allow / Monitor / Warn / Block as configured]
 F --> G[Log event and preserve investigation evidence]
```

A regex can find a candidate value; proximity adds context; fingerprinting compares against indexed reference content; identification recognises the content; classification labels its sensitivity; policy determines the action.

## 8. Practical examples
- A file named `invoice.pdf` contains executable bytes: extension says PDF, signature/structure indicates otherwise.
- A long digit sequence appears alone: a regex may match it, but proximity to terms such as `card` or `payment` can improve context.
- A confidential source document is indexed: fingerprint comparison may identify copied or derived content even if the filename changes.
- A file is classified as confidential: classification alone does not block it; a matching rule and an enforcing action are still required.

## 9. Operational troubleshooting sequence
1. Prove traffic reached the relevant Secure Access inspection path; check PAC, tunnel, routing and policy steering.
2. Confirm the activity and destination are supported by that inspection feature.
3. Verify TLS inspection and certificate trust for applicable HTTPS traffic.
4. Identify the real file type; compare extension, MIME, signature and parser result.
5. Check size, archive nesting, encryption, password protection, corruption and timeouts.
6. Confirm the relevant detector ran and whether content was extracted.
7. Verify DLP classification, rule scope, precedence and action.
8. Correlate timestamps, user/device, destination, file hash/type/size, rule/profile, inspection result and enforcement event.

## 10. Knowledge-check answers
- **Why is extension insufficient?** It is user-controlled metadata and can be renamed.
- **Hash reputation vs sandbox?** Reputation checks whether a hash is already known; sandboxing observes behaviour in isolation.
- **Why does TLS decryption matter?** HTTPS hides payload content from an intermediary unless an authorised inspection path decrypts it.
- **What does password protection change?** Inner content may not be extractable; the file must be treated according to the configured uninspectable-content policy.
- **Does sandboxing guarantee prevention of the first download?** Not always. An unknown sample may be allowed before a delayed verdict; later intelligence can protect subsequent attempts.
- **What evidence proves a scan failure?** Traffic path, policy, decryption, file metadata/hash, size/format, parser status, scan submission/verdict and enforcement logs.

## Sources and verification
Cisco Secure Access Help Center: https://docs.sse.cisco.com/  
Cisco product-specific limits and supported formats must be rechecked against current documentation and the tenant's enabled features. General file-format, parsing, regex and sandbox concepts are vendor-neutral. Study completion does not imply tenant verification.


## ABC Corp scenario
ABC Corp employees exchange HR documents and archives. An employee uploads `employees.zip`, which contains nested documents. Do not trust the ZIP extension alone: identify the archive, inspect supported members, extract readable content, and evaluate the content with the relevant DLP and malware controls. If a member is encrypted, unsupported or exceeds inspection limits, record that limitation and apply the configured uninspectable-content handling policy. Do not describe an uninspected member as clean.

### Detector and classification sequence
```mermaid
flowchart TD
 A[File enters inspection path] --> B[Identify actual type and parse content]
 B --> C[Regex / keyword detectors]
 B --> D[Fingerprint comparison using indexed template]
 C --> E[Proximity and context checks]
 D --> F[Match evidence]
 E --> F
 F --> G[Identification]
 G --> H[Classification]
 H --> I[Policy scope and configured action]
```


## Sources and current Cisco terminology
- [Built-in Data Identifiers](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/built-in-data-identifiers-intro/built-in_data_identifiers.html) — updated 23 November 2026; pattern matching, Bloom filters, dictionaries, ML identifiers, thresholds, proximity and custom regex behavior.
- [Manage the Data Loss Prevention Policy](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/data-loss-prevention-intro/manage-data-protection-policies.html) — updated 7 December 2026; DLP policy structure, false-positive tuning and service limits.
