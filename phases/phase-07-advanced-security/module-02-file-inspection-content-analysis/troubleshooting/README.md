# Module 2 — Troubleshooting playbook

## Symptom: file is downloaded but no inspection event appears

1. Confirm the endpoint's traffic path and timestamp. Check PAC/proxy, tunnel, routing, local breakout, and bypass configuration.
2. Confirm the destination and user matched the intended access rule.
3. Confirm the rule references the intended security profile.
4. Verify decryption and certificate trust for the specific destination.
5. Check whether the file type, size, or transfer method is supported.
6. Search Security Activity / Activity Search using the narrowest available time, user, destination, and file evidence.

## Symptom: file is allowed but expected to be blocked

- Determine whether the file hash was known to reputation services at the time.
- Review antivirus verdict and category, not only the final allow result.
- Check whether the file was inside an archive and whether archive extraction limits applied.
- Check file size and scanner-specific limits.
- Confirm whether sandbox analysis was enabled, eligible, submitted, and completed.
- Confirm the enforcement action and whether the event was monitor-only.

## Symptom: HTTPS downloads are not inspected

- Confirm decryption is enabled for the applicable internet security profile.
- Check destination exclusions and decryption bypass rules.
- Check whether the endpoint trusts the deployed certificate.
- Review certificate pinning, mutual TLS, application incompatibility, and TLS errors.
- Verify private-resource decryption separately for private-access destinations.

## Symptom: archive is blocked or inner files are not inspected

- Check whether the archive is password-protected.
- Check recursion depth and nested archive structure.
- Check for corrupt or malformed archive content.
- Review the product's protected-archive and over-limit behaviour.
- Do not infer that an inner file was scanned merely because the outer archive produced an event.

## Symptom: sandbox analysis is missing or delayed

- Confirm File Inspection is enabled first.
- Confirm file analysis is separately enabled in the relevant security profile.
- Check supported file type, sample size, licensing, quota, and submission status.
- Correlate the Secure Access event with the Secure Malware Analytics sample/submission record.
- Distinguish “not eligible,” “not submitted,” “queued,” “analysis complete,” and “verdict available.”

## Minimum incident evidence

Record timestamp/timezone, user, device, source IP, destination, file name, hash, size, policy/rule/profile, decryption status, scanner verdict, archive category, sandbox submission/status, enforcement result, and relevant event IDs.

> Never use live malware to reproduce a production issue. Use benign files, vendor-provided test workflows, or an approved isolated malware-analysis lab.
