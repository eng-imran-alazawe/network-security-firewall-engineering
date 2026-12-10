# VLAN segmentation and routed access

IEEE 802.1Q tags identify VLAN membership on trunk links. Access ports normally carry untagged traffic for a single VLAN. VLANs isolate broadcast domains, but inter-VLAN routing can reconnect them; security enforcement must therefore occur at the routed boundary.

My previous network work includes access/trunk configuration, inter-VLAN routing, static routes, OSPF, BGP and network automation. This reference design places the gateways on the firewall to enforce east-west traffic policy. Avoid parallel routing paths that bypass inspection. Verify VLAN membership, trunk allowed lists, gateway addressing, ARP and route selection before investigating application policy.

The management VLAN is not a general user network. Restrict administrative sources and protocols, and avoid exposing device management to the DMZ or Internet.
