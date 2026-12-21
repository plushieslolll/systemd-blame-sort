#!/usr/bin/env python3
"""Filter slow systemd units by startup time in milliseconds"""
import json
import math
import sys
import re

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 systemd-blame-sort.py [--jsonl] [MIN_MS]")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Pipe systemd-analyze blame. Unit activations can overlap, so these durations do not add up to boot time. Default cutoff: 0 ms.')
    print('Example: python3 systemd-blame-sort.py 500 < example.txt')
    sys.exit(0)

if len(sys.argv) > 2:
    sys.exit('Expected one cutoff in milliseconds')
try:
    cutoff = float(sys.argv[1]) if len(sys.argv) > 1 else 0
except ValueError:
    sys.exit('Expected a numeric cutoff in milliseconds')
if not math.isfinite(cutoff) or cutoff < 0:
    sys.exit('Cutoff must be finite and nonnegative')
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
    if jsonl:
        print(json.dumps({
            'unit': name,
            'milliseconds': ms,
        }, allow_nan=False))
    else:
        print(f'{duration} ms {name}')
