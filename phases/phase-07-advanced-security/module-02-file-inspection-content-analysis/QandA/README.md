# Module 2 — Knowledge checks and answer guide

**Status: Completed study — 8 December 2026.**

## Questions
1. Why is a filename extension insufficient to identify a file securely?
2. Distinguish extension, MIME type, magic bytes and structural parsing.
3. What is the difference between static inspection and dynamic analysis?
4. Why might an archive be only partially inspected?
5. How are TLS encryption and file-level encryption different?
6. What does regex do in a DLP detector?
7. What does proximity add to a pattern match?
8. What is an indexing template used for in fingerprint-based detection?
9. Distinguish identification from classification.
10. Does classification automatically block a file?
11. What evidence should be collected when a user says a file was allowed?
12. Why should a scanner's stated size limit not be generalised to every inspection engine?

## Answer guide
1. An extension is user-controlled metadata; a renamed file retains its original bytes.
2. Extension is the suffix; MIME is declared content metadata; magic bytes are format signatures; structural parsing validates internal organisation.
3. Static inspection analyses content without execution. Dynamic analysis runs the sample in an isolated environment and observes behaviour.
4. Unsupported formats, nested archives, size/nesting limits, encryption, passwords, corruption or timeouts can prevent extraction.
5. TLS protects data in transit. File-level encryption protects the file payload itself; decrypting TLS does not unlock the file.
6. Regex matches text that conforms to a defined pattern, such as a formatted identifier. Patterns require testing to control false positives.
7. Proximity checks whether related terms/patterns occur close together, adding context to an isolated match.
8. It prepares/indexes known reference content for later fingerprint comparison; exact mechanics depend on the product.
9. Identification detects what content/file is present; classification assigns a sensitivity or business category.
10. No. A matching policy, scope and enforcing action are required.
11. User/device/time, destination/activity, traffic path, file name/type/size/hash, TLS result, parser/inspection result, detector, policy/rule, action and event evidence.
12. Limits apply to a particular scanner and method. Confirm the exact feature, direction and current Cisco documentation.

## Completion record
The learner studied the full module and requested the module be marked complete on 8 December 2026. This records learning, not hands-on tenant verification.
