# Module 5.8 — Internet Security Monitoring and Troubleshooting — Troubleshooting

## Investigation sequence

1. Identify user, device, location, application and destination.
2. Prove the relevant traffic reaches Secure Access using the configured steering method.
3. Confirm the intended security service and inspection conditions apply.
4. Check identity, destination, policy scope, action and exceptions.
5. Review events and reports for the same timestamp and user.
6. Reproduce with a controlled, approved test.

## Evidence checklist

- User/group and endpoint.
- Branch tunnel, Secure Client or PAC state.
- DNS resolver and result.
- TLS inspection/certificate state where relevant.
- Destination URL/domain and file type.
- Matched policy, action and event.
- Any bypass, exclusion or unsupported-content condition.

## Do not assume

- A tunnel being UP means all traffic uses it.
- PAC steers every application.
- DNS protection sees the full URL path.
- HTTPS inspection works without trusted certificates.
- A file from a permitted domain is safe.
- A malware verdict and DLP decision answer the same question.
