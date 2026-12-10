# Security architecture

A firewall enforces boundaries between networks with different trust requirements. The reference topology uses routed interfaces and a virtual router rather than relying on VLAN separation alone. Addresses are illustrative and must be adapted to the authorized environment.

| Zone | Network | Gateway | Purpose |
|---|---|---|---|
| users | 10.10.10.0/24 | 10.10.10.1 | Client workloads |
| servers | 10.10.20.0/24 | 10.10.20.1 | Internal applications |
| dmz | 10.10.30.0/24 | 10.10.30.1 | Published web service |
| management | 10.10.99.0/24 | 10.10.99.1 | Administrative access |
| untrust | 192.0.2.0/24 | upstream 192.0.2.1 | Documentation-only external network |

The firewall owns the gateways; switches carry VLANs to the appropriate routed interfaces. An upstream default route provides external reachability. Return traffic must traverse the same stateful inspection path unless the design explicitly supports asymmetric routing. Management access should use a separate administrative path, MFA where supported, and restricted source addresses.

Before implementation, document dependencies, address overlaps, DNS, NTP, authentication and expected traffic directions. Establish a recovery path before changing management or routing policies.
