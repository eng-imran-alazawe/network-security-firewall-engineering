# Offline policy validation

Run `python automation/validate_policy.py` from the repository root (Python 3 required). The script parses CIDR networks using ipaddress, checks rule names, protocol and port values, flags broad allow rules and requires a final IPv4 catch-all deny. It also detects an early catch-all deny that would shadow later rules.

This is a static quality gate, not a firewall simulator. It cannot verify device-specific syntax, application dependencies, IPv6 policy completeness, all shadowed rules, actual routing or runtime enforcement. Review the matrix and test the deployed configuration separately.
