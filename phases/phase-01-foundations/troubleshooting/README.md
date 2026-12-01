# Phase 1 — Troubleshooting

1. Identify user, device, destination and requested action.
2. Establish the intended traffic path.
3. Separate identity/authentication failure from authorisation failure.
4. Identify which security capability should enforce the control.
5. Verify policy match and event evidence.

Common trap: a user can sign in but fail to open an app. Investigate group membership, resource policy, device context, traffic path, DNS, connector reachability and logs rather than assuming authentication is broken.