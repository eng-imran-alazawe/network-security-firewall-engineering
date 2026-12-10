# Network Security & Firewall Engineering

**Imran Al-Gayyali | ICT Engineering — Data Networks**

This portfolio integrates my practical networking, firewall configuration, routing, switching, Linux administration and infrastructure automation experience into a segmented network security reference architecture. I have configured Palo Alto firewalls, VLANs, routing, NAT and network services in engineering environments. The configurations in this repository are newly constructed reference implementations, not recovered device exports or claims of production deployment.

## Engineering architecture

```mermaid
flowchart LR
 U[Users VLAN 10] --> F[Stateful NGFW]
 M[Management VLAN 99] --> F
 F --> S[Servers VLAN 20]
 F --> D[DMZ VLAN 30]
 F --> W[Untrust / upstream]
 F -. Logs .-> L[Security monitoring]
```

Traffic is classified by ingress interface and zone, routed toward its destination, evaluated against translation and security policies, and tracked in a session table. Segmentation limits lateral movement; explicit access rules preserve required application flows. Logging provides evidence for operational decisions rather than merely recording that a rule exists.

## Engineering documentation

| Domain | Implementation |
|---|---|
| Architecture | [Trust boundaries and addressing](architecture/README.md) |
| NGFW | [PAN-OS configuration and packet processing](palo-alto/README.md) |
| Policies | [Rule design and policy matrix](policies/README.md) |
| NAT | [Source and destination translation](nat/README.md) |
| Segmentation | [VLAN and routed security](segmentation/README.md) |
| VPN | [IPsec design](vpn/README.md) |
| Analysis | [Packet inspection](analysis/README.md) |
| Linux | [Stateful nftables reference](linux-firewall/README.md) |
| Operations | [Hardening, threat prevention and troubleshooting](operations/README.md) |
| Automation | [Offline policy validation](automation/README.md) |
| Evidence | [Practical experience and validation boundaries](evidence/README.md) |

## Engineering principles

Default-deny between security domains, narrowly scoped management access, explicit application dependencies, symmetric routing, controlled configuration changes and reproducible verification. NAT is not an access-control mechanism. A successful ping does not establish application availability or prove that forbidden flows are blocked.

## Related work

[Network infrastructure](https://github.com/eng-imran-alazawe/network-infrastructure-engineering) · [Ansible automation](https://github.com/eng-imran-alazawe/ansible-infrastructure-automation) · [DevSecOps](https://github.com/eng-imran-alazawe/devsecops-container-security)
