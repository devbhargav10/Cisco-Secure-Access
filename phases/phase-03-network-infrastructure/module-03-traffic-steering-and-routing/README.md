# Module 3: Traffic Steering and Routing

Traffic steering determines which requests use Secure Access and which are direct, bypassed, or handled elsewhere. Learn the distinction between network routing, DNS decisions, client steering, proxy/PAC behavior and policy enforcement.

```mermaid
flowchart TD\ Traffic[User/device traffic] --> Classification[Destination and traffic type]
 Classification --> Steering{Configured steering?}
 Steering -->|Yes| Secure[Secure Access service path]
 Steering -->|No / bypass| Direct[Direct or alternate path]
 Secure --> Control[Applicable policy and inspection]
 Control --> Outcome[Allow/block/other configured action]
 Direct --> Outside[Not inspected by that path]
```

## Study checklist
- Understand route and DNS behavior in the environment.
- Identify split-tunnel and bypass rules.
- Learn proxy/PAC scope and client steering behavior.
- Identify steering precedence and exception behavior from official documentation.
- Test one known steered and one direct request.
- Verify events and source/destination paths.
