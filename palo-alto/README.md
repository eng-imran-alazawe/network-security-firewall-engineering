# Palo Alto NGFW engineering

PAN-OS separates interface configuration, routing, security zones, NAT and security policy. A Layer 3 interface needs an address, zone and virtual router association. The virtual router selects the forwarding path; the zone defines a security-policy boundary. A candidate configuration does not become active until committed.

App-ID identifies applications using protocol decoding and traffic characteristics, rather than relying solely on ports. A security rule can restrict applications, users, addresses and services. Application-default limits allowed applications to their defined default ports. Some applications require dependencies; verify these in the relevant PAN-OS release. Stateful inspection associates return packets with an established session.

## Implementation sequence

1. Configure Network > Interfaces and assign Layer 3 interfaces.
2. Create zones and associate interfaces with the virtual router.
3. Configure connected and default routes; verify next-hop reachability.
4. Create address objects and application-specific security rules.
5. Add NAT rules where translation is necessary.
6. Attach licensed security profiles, enable logging, validate and commit.

The accompanying CLI fragment illustrates interface and zone configuration. Interface names and virtual-router names must match the actual appliance. Review the candidate configuration before committing. Do not apply remotely without a recovery path.

## Operational commands

```text
show interface all
show routing route
show session all
show jobs all
```

These inspect interface state, forwarding entries, tracked sessions and commit jobs respectively. Use Monitor > Traffic to correlate source/destination zones, original and translated addresses, application, action, bytes and session-end reason. A session ending normally is different from a policy denial or an application timeout.
