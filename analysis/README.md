# Packet analysis and troubleshooting

Capture only traffic you are authorized to inspect. Use a narrow filter and avoid publishing packet captures containing credentials or personal data.

```bash
ip addr show
ip route get 10.10.20.10
sudo tcpdump -ni eth0 -c 30 'host 10.10.20.10 and tcp port 443'
curl --connect-timeout 5 https://10.10.20.10/
```

The first command lists interfaces and addresses. The second identifies the selected route. tcpdump disables name resolution (-n), selects an interface (-i), limits captured packets (-c) and filters HTTPS traffic. curl tests the application connection; certificate validation may fail when using an IP instead of the service hostname. Use the actual trusted hostname for TLS validation.

Wireshark display filters such as `tcp.flags.syn == 1`, `dns`, and `ip.addr == 10.10.20.10` help isolate connection setup, name resolution and host-specific traffic. Repeated SYN packets without replies suggest a path, filtering or service issue; a TCP reset suggests an active rejection or closed service. Compare captures on both sides of the firewall and correlate timestamps with session logs.
