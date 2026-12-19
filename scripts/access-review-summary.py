#!/usr/bin/env python3
"""Starter learning template: summarise an access review CSV by decision/status.

Usage: python3 access-review-summary.py access-review-template.csv
Sample/demo only - fictional data.
"""
import csv, sys
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "access-review-template.csv"
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(f"Total rows: {len(rows)}")
for field in ("decision", "status", "access_level"):
    counts = Counter((r.get(field) or "(blank)").strip() or "(blank)" for r in rows)
    print(f"\nBy {field}:")
    for k, v in sorted(counts.items()):
        print(f"  {k}: {v}")
overdue = [r for r in rows if (r.get("status") or "").strip().lower() == "overdue"]
if overdue:
    print(f"\nOverdue rows needing follow-up: {len(overdue)}")
