# Traffic Steering Troubleshooting

```mermaid
flowchart TD
 Missing[No expected inspection event] --> Client[Client or proxy steering configuration]
 Client --> DNS[DNS resolution and destination]
 DNS --> Bypass[Split tunnel/bypass/exclusions]
 Bypass --> Path[Confirm actual route/path]
 Path --> Coverage[Supported feature and traffic type?]
 Coverage --> Event[Review logs and test result]
```

No event may indicate traffic never reached the service. Confirm path before changing security rules.
