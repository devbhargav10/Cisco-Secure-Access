# Module 2: Authentication and Federation

Authentication verifies who the user is. Federation allows an application/service to rely on an external identity provider through configured trust. SAML and OIDC are common federation protocols, but exact supported configurations and claim requirements must be checked against Cisco documentation and the selected IdP.

```mermaid
sequenceDiagram
 participant U as User
 participant SA as Secure Access
 participant IdP as Identity Provider
 U->>SA: Start sign-in
 SA->>IdP: Redirect/authentication request
 IdP->>U: Authenticate (credentials/MFA as configured)
 U->>IdP: Complete authentication
 IdP-->>SA: Federation response/token
 SA->>SA: Validate response and establish identity
 SA-->>U: Continue access workflow
```

## Common integration checks
Configured domains, issuer/entity identifiers, callback/ACS URLs, certificates/keys, protocol bindings, claims/attributes, clock/time skew, MFA policy, user matching and sign-in logs. Treat exact protocol settings as source-verified configuration, not guesses.
