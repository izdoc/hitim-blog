# 13 — Operations, Hardening, Detection & Incident Response

## Security baseline
- Hardware/software inventory (Router, Switch, AP, Firewall, VPN Gateway, Load Balancer, DNS/DHCP).
- Segmentation map: zones, VLAN/subnet, trust boundaries, system owners.
- Remove legacy WEP/Telnet; disable unused services, manage secure SNMPv3 when appropriate.
- SSH keys/MFA/central AAA, RBAC; patch firmware/OS, backup configs.
- NTP accurate clocks for log correlation; syslog/SIEM central collection.
- No direct public database exposure; enforce certificate validation and minimum TLS policy.

## Firewall policy lifecycle
1. Request: owner, system, source, destination, ports, business rationale.
2. Risk review: sensitivity of zones, data flows, alternatives, time window.
3. Implementation: change approval, config backup, version control where supported.
4. Verification: authorized positive and negative connectivity tests, log review.
5. Expiry: temporary permissions auto-expire or are periodically reviewed.
6. Audit: duplicate, shadowed, broad `ANY`, unused, stale rules; evidence retained.

## Vulnerability and configuration management
Assess exposed ports from approved hosts; compare `nmap` results with expected attack surface; distinguish actual services from port-name guesses. Prioritize reachable high-risk services, insecure protocols, exposed management interfaces, stale TLS certificates, patch status and unauthorized configuration drift.

## Incident response (NIST-aligned lifecycle)
- **Prepare:** telemetry, asset owners, contacts, IR playbooks, backups.
- **Detect/Analyze:** alert/context, evidence preservation, scope and severity.
- **Contain:** scoped ACLs/WAF, isolate affected host/VLAN, credential rotation with approval.
- **Eradicate/Recover:** address root cause, restore and validate service, monitor recurrence.
- **Lessons Learned:** improve detection, architecture, configuration and governance.

### Scenario: suspected ARP poisoning
Signals: gateway MAC changes unexpectedly, conflicting ARP mappings, end-user traffic anomalies. Verify legitimate HSRP/VRRP/failover before alleging attack. Use port/VLAN mapping, DAI logs, trusted packet capture to investigate. Limit exposure; don't blindly deploy static ARP everywhere.

### Scenario: DDoS
Differentiate origin bandwidth saturation vs application exhaustion; contact upstream provider, enable DDoS mitigation, use rate-limit/WAF policies, validate legitimate-user access, preserve logs.

### Scenario: TLS MITM warning
Do not disable server certificate checking. Validate SAN/chain/time, trusted enterprise interception policies, system clock, proxy configuration and recently rotated certs.

## Engineering KPIs
| Metric | Interpretation |
|---|---|
| Critical denied flows | Can signal attacks or app misconfiguration; investigate context |
| Firewall rule % with owner/expiry | Governance |
| Unauthorized inter-zone reachability | Segmentation effectiveness |
| Mean Time to Detect (MTTD) | Monitoring effectiveness |
| Mean Time to Respond (MTTR) | IR efficiency |
| Certificates expiring <30d | Continuity/control risk |
| Network availability SLO | CIA Availability |
| Restore test success | Disaster recovery readiness |

## Governance / checklist
- [ ] Authorized diagrams up to date
- [ ] Inbound and egress policy least privilege
- [ ] No default shared root credentials
- [ ] Encryption in transit on sensitive paths
- [ ] Central logs and synchronized clocks
- [ ] Tested alerting / backup / rollback
- [ ] Periodic access reviews & incident drills

**Lưu ý:** áp dụng trên Production theo Change Management; tabletop/lab examples không chứng minh cấu hình đã được triển khai.
