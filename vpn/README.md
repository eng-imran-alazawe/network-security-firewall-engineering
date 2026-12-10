# Secure connectivity reference

IPsec protects IP traffic between authenticated peers. IKEv2 negotiates security associations; ESP provides confidentiality and integrity. A route-based VPN uses a tunnel interface and routing entries to direct selected prefixes through the encrypted path.

Define peer addresses, authenticated identities, approved cryptographic proposals, tunnel interfaces, remote prefixes and security zones. Use certificates or securely managed secrets, not credentials stored in Git. UDP 500 and 4500 may be needed for IKE and NAT traversal. Confirm compatible proposals, routing, security rules and MTU before diagnosing application issues. A negotiated tunnel does not prove that protected networks are reachable.

This is a design reference, not a claim of a completed Palo Alto IPsec deployment.
