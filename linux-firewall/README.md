# Linux stateful firewall reference

nftables provides kernel packet filtering through Netfilter. Input controls traffic destined for the host, forward controls routed traffic, and output controls locally generated traffic. Connection tracking allows established and related packets without reopening every ephemeral return port.

The example is a host firewall, not the full routed NGFW design. It allows loopback, established sessions, ICMP and management SSH from one illustrative address. It denies other unsolicited inbound traffic. It is not automatically installed by this repository.

Use `sudo nft -c -f host.nft` to check configuration on an authorized Linux test host. The `-c` option checks without applying. Applying firewall rules may interrupt access; use console access and a rollback plan. Inspect existing rules before merging.
