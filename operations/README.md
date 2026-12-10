# Firewall operations and hardening

## Threat prevention

NGFW security profiles inspect permitted traffic for threats. Antivirus, vulnerability protection, anti-spyware, URL filtering and file controls depend on platform capabilities and licensing. Attach appropriate profiles to allow rules, maintain signatures, and review false positives before changing enforcement. TLS inspection requires certificate management, privacy review and documented exceptions; encrypted payloads cannot always be inspected without it.

## Operational workflow

Record the business requirement, source, destination, application, owner and expiry. Back up the configuration, review the candidate diff, validate, commit during an approved window and test positive and negative flows. Retain a rollback configuration and verify administrative access after changes. Forward relevant logs to monitoring infrastructure, synchronize clocks and restrict log access.

## Troubleshooting decision path

| Symptom | Investigation |
|---|---|
| No gateway response | Interface state, VLAN, ARP, subnet mask |
| Gateway works but remote network fails | Route table, next hop, return path |
| TCP handshake fails | Security rule, NAT, listener, packet captures |
| TCP works but application fails | App-ID, DNS, TLS, application dependencies |
| VPN established but no traffic | Protected prefixes, tunnel route, zone policy |
| Unexpected access | Rule order, broad objects, intrazone defaults |

Avoid solving a connectivity problem by permanently disabling inspection or adding an unrestricted allow rule. Use a narrowly scoped, logged diagnostic change only when authorized.
