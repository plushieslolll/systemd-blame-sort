#!/usr/bin/env python3
"""Filter slow systemd units by startup time in milliseconds"""
import sys
import re
cutoff = float(sys.argv[1]) if len(sys.argv)>1 else 0
rows = []
for row in sys.stdin:
    fields = row.split()
    if len(fields)<2:
        continue
    total = 0
    for token in fields[:-1]:
        part = re.fullmatch(r'(\d+(?:\.\d+)?)(min|ms|s|h|us|µs)',token)
        if not part:
            break
        total += float(part[1])*{'min':60000,'s':1000,'ms':1,'h':3600000,'us':.001,'µs':.001}[part[2]]
    else:
        if total >= cutoff:
            rows.append((total,fields[-1]))
for ms, name in sorted(rows, reverse=True):
    duration = f'{ms:.3f}'.rstrip('0').rstrip('.')
    print(f'{duration} ms {name}')
