# Module 2 — Knowledge checks and answer guide

Use this after studying the module. Try to answer each question before opening the answer.

## Questions

1. Why is a filename extension insufficient to identify a file securely?
2. What is the difference between a hash reputation lookup and sandbox analysis?
3. Why does TLS decryption matter for content inspection?
4. What happens to inspection confidence when an archive is password-protected?
5. Why should a 50 MB scanner limit be described precisely?
6. If a sandbox verdict arrives after the first download, what protection can it provide?
7. A user reports a file was allowed. What evidence should be collected before concluding the scanner failed?
8. How would you prove whether traffic bypassed Secure Access or matched a rule without file inspection?

## Answer guide

1. Extensions are user-controlled labels and can be renamed. Compare extension, MIME metadata, file signature, parser result, and security verdict as separate signals.
2. A reputation lookup checks whether a hash is already known. A sandbox executes or opens a sample in an isolated environment and observes behaviour. A reputation result is fast but may not know a new sample; sandboxing adds behavioural evidence but may be delayed or unavailable for some files.
3. HTTPS encrypts the payload. Without an authorized decryption path, an intermediary generally cannot inspect the file's content. Verify decryption policy, certificate trust, exclusions, and the actual traffic path.
4. The scanner cannot unpack the archive without its password, so inner files remain unavailable for content scanning. The product may block or categorize the protected archive; verify the configured and documented action.
5. Limits apply to a specific engine and scan method. Cisco documents its antivirus scanner scans the first 50 MB; do not generalize that statement to every inspection feature or every product path.
6. The verdict can update reputation/intelligence and help block later attempts. It does not necessarily prevent the first download of a previously unknown sample.
7. Collect user/device/time, destination, file name/type/size/hash, traffic path, rule/profile, decryption status, inspection verdict, archive/size limits, sandbox submission and verdict, and enforcement evidence.
8. Correlate endpoint steering (PAC/tunnel/routing), source and destination, Secure Access activity records, matched rule/profile, decryption result, and inspection event. Absence of a block alone does not prove bypass.

## Scoring rubric

- **Strong:** explains the mechanism, dependency, limitation, and evidence needed.
- **Developing:** names the feature but cannot explain its failure modes.
- **Revisit:** assumes extension equals type, encrypted traffic is inspectable without decryption, or sandboxing always prevents the first download.
