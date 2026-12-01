# Secure Access Overview Troubleshooting

```mermaid
flowchart TD
 Issue[Access or security issue] --> Category[Classify: web, private app, branch, identity]
 Category --> Path[Confirm expected traffic path]
 Path --> Identity[Verify identity/context]
 Identity --> Policy[Review policy result]
 Policy --> Resource[Check target service/resource]
 Resource --> Logs[Collect event and timestamps]
```

Classify the request before troubleshooting. A web request, branch network flow and private-app session have different paths and controls.
