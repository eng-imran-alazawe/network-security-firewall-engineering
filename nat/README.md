# Network address translation

Source NAT replaces the source address for outbound traffic. Dynamic IP and Port translation (PAT) allows multiple clients to share an external address while preserving separate sessions. Destination NAT maps a published address to an internal service. Translation changes packet addressing; it does not authorize the connection.

Reference outbound mapping: 10.10.10.0/24 to the external interface address for explicitly approved outbound applications. Reference inbound mapping: 192.0.2.20:443 to 10.10.30.10:443. The upstream network must route the published address to the firewall or provide appropriate address resolution. The reference policy matrix deliberately does not grant general Internet access.

For PAN-OS destination NAT, the security rule uses the original destination address and the post-NAT destination zone. NAT rules use original packet criteria, including the pre-NAT destination zone. Verify rule order and the actual routing decision. Configure the NAT rule under Policies > NAT and a separate security rule under Policies > Security. Inspect the translated session and return route during validation.
