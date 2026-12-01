# Foundations Troubleshooting

```mermaid
flowchart TD
 Symptom[Security coverage unclear] --> Scope[Identify user, device, app and traffic]
 Scope --> Model[Is this network access, private app access or web traffic?]
 Model --> Path[Determine required traffic path]
 Path --> Control[Map expected security control]
 Control --> Verify[Check evidence/events and test]
```

Avoid confusing product names with controls: first classify the use case, then select the service and path.
