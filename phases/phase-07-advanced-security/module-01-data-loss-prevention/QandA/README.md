# DLP — Questions and answers

**Authentication vs authorisation?** Authentication proves who the user is; authorisation decides what they may access. Device posture adds endpoint compliance context.

**SWG vs CASB vs DLP?** SWG controls eligible web traffic; CASB governs supported cloud-app usage; DLP detects and controls sensitive content exposure/movement.

**If DLP allows a OneDrive upload, is external sharing automatically allowed?** Not necessarily. Upload and later sharing are distinct activities and may need separate rules/coverage.

**Does a file extension prove its contents?** No. Use actual file structure/signature and inspection.

**Can an encrypted archive be inspected?** Not necessarily. If the service cannot decrypt it, its contents may be unavailable. Define safe handling.

**Does sandboxing replace DLP?** No. Malware analysis looks for malicious behaviour; DLP looks for sensitive data and policy violations.

**Why might mobile traffic bypass DLP?** The device may use a direct ISP path rather than corporate steering. Corporate identity alone does not force traffic through inspection.

**Expected DLP block did not happen?** Check steering/API coverage, identity/activity scope, TLS/API prerequisites, classification match, action, event evidence and unsupported/encrypted/oversized content.

**Safer rollout?** Monitor first, tune false positives, validate allowed/blocked cases, then enforce gradually with documented exceptions and rollback.