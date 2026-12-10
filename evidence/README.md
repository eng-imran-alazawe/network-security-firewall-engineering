# Practical experience and validation

My prior engineering work includes Palo Alto firewall configuration, routed and switched networks, VLANs, NAT, firewall policies and packet-based diagnostics. In Ansible network automation work I used four EXOS switches and a VyOS router, collected configuration and operational data, and documented VLAN isolation checks. My Proxmox work included diagnosing DHCP connectivity with packet captures.

This repository consolidates those competencies into a new reference design. Original Palo Alto exports, exact historical rule identifiers and device logs were not available for verification. No VPN negotiation, threat-prevention detection or PAN-OS commit result is claimed here. The addresses and policy matrix are illustrative.

The offline Python checker is tested with synthetic policy data. It does not emulate PAN-OS packet processing, App-ID, NAT or session tracking. Device validation remains a separate authorized implementation step.
