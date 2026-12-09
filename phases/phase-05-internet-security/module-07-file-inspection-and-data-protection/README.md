# Module 7 — File Inspection and Data Protection


## Why file inspection matters

A web request may carry a document or executable. File inspection can provide content-level security signals, while data protection controls evaluate whether sensitive information is being transferred in a way that violates policy.

## Inspection dependencies

- Traffic must reach the relevant inspection service.
- HTTPS content inspection may depend on TLS decryption.
- The file type and size must be supported.
- Encrypted or password-protected content may not be inspectable.
- Application, protocol and policy support must be checked.

## DLP relationship

Malware inspection asks whether content is malicious. DLP asks whether the content contains protected information and whether the transfer is permitted. These are different questions and can apply to the same file.

## Example

An HR employee uploads a salary spreadsheet to a cloud storage service. A malware control may find no threat, while DLP may still block or monitor the upload because it contains sensitive HR information.

## Uninspectable content policy

Define how the organization handles unsupported, encrypted, oversized or otherwise uninspectable files. Avoid assuming that inability to inspect means the file is safe.

## Investigation checklist

- Identify the user, application, destination and activity.
- Verify the traffic path and decryption status.
- Determine whether the file type/content was inspectable.
- Review the relevant malware and DLP policies separately.
- Check Monitor versus Block action.
- Review the recorded event and enforcement result.


## File and data-protection decision path
```mermaid
flowchart TD
 A[Web or SaaS file activity] --> B{Traffic or API integration in scope?}
 B -->|No| C[Fix steering or integration coverage]
 B -->|Yes| D{Content is supported and readable?}
 D -->|No| E[Check encryption, type, size, archive and parser limits]
 D -->|Yes| F[File identification and content extraction]
 F --> G{Sensitive data or malware signal?}
 G -->|DLP match| H[Evaluate DLP rule and action]
 G -->|Malware signal| I[Evaluate threat/malware policy]
 H --> J[Verify event and enforcement]
 I --> J
```
