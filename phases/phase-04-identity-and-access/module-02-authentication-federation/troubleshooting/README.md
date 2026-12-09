# Authentication Troubleshooting

```mermaid
flowchart TD
 Login[Login fails] --> Redirect[Check redirect and endpoint URLs]
 Redirect --> Trust[Issuer, certificate and trust]
 Trust --> Claims[Claims/attributes and user mapping]
 Claims --> IdP[IdP sign-in/MFA policy]
 IdP --> Time[Time skew and protocol response]
 Time --> Logs[Correlate IdP and Secure Access logs]
```

Distinguish authentication failure from post-login authorization denial. Record user, time, error, IdP logs and service-side event.
