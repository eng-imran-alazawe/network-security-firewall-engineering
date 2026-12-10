#!/usr/bin/env python3
"""Validate basic structure and risky broad allows in a reference policy CSV."""
import csv
import ipaddress
import sys
from pathlib import Path

def validate(path):
    with open(path, newline='', encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))
    errors = []
    names = set()
    for i, row in enumerate(rows, 1):
        try:
            name = row['name']
            if not name or name in names:
                errors.append(f'Rule {i}: missing or duplicate name')
            names.add(name)
            src = ipaddress.ip_network(row['source'])
            dst = ipaddress.ip_network(row['destination'])
            action, proto, port = row['action'], row['protocol'], row['port']
            if action not in {'allow', 'deny'} or proto not in {'tcp', 'udp', 'any'}:
                errors.append(f'{name}: invalid action or protocol')
            if port != 'any' and (not port.isdigit() or not 1 <= int(port) <= 65535):
                errors.append(f'{name}: invalid port')
            if action == 'allow' and (proto == 'any' or port == 'any' or dst.prefixlen == 0 or 'any' in (row['source_zone'], row['destination_zone'])):
                errors.append(f'{name}: overly broad allow')
            if action == 'deny' and src.prefixlen == dst.prefixlen == 0 and row['source_zone'] == row['destination_zone'] == 'any' and proto == port == 'any' and i != len(rows):
                errors.append(f'{name}: catch-all deny shadows later rules')
        except (KeyError, ValueError, TypeError) as exc:
            errors.append(f'Rule {i}: {exc}')
    if not rows or any(rows[-1].get(k) != v for k,v in {'action':'deny','source_zone':'any','destination_zone':'any','source':'0.0.0.0/0','destination':'0.0.0.0/0','protocol':'any','port':'any'}.items()):
        errors.append('Missing final IPv4 catch-all deny')
    return errors

if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'policies/rules.csv'
    errors = validate(path)
    print('\n'.join(errors) if errors else 'Policy structure checks passed')
    sys.exit(bool(errors))
