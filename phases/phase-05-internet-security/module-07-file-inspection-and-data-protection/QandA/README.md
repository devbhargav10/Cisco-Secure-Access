# Module 7 — File Inspection and Data Protection — Knowledge Check

1. **Why is a filename extension insufficient to identify a file?**
   - Extensions can be renamed or spoofed; use content signatures and structural parsing where supported.
2. **What is the difference between file inspection, DLP and malware analysis?**
   - File inspection identifies/parses content; DLP detects sensitive data and evaluates policy; malware analysis evaluates maliciousness.
3. **What is the difference between TLS encryption and file-level encryption?**
   - TLS protects the transport session; file-level encryption protects the file itself and may keep its contents unreadable after TLS decryption.
4. **Why might an archive not be fully inspected?**
   - Size, expansion ratio, nesting depth, member count, unsupported format, corruption, password protection or timeout limits.
5. **Does inability to parse a file mean it is safe?**
   - No. It means the content was not fully inspected; apply the configured uninspectable-content handling policy.
6. **What should be recorded during a file-inspection incident?**
   - User, destination, activity, file hash/type/size, actual inspection path, parser result, encryption/limits, detector match, rule action and enforcement event.
