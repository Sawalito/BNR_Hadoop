#!/usr/bin/env python3
import sys

TOTAL_KEY = "__TOTAL__"


all_counts = {}

for line in sys.stdin:
    try:
        key, value = line.strip().split('\t')
        count = int(value)
        
        all_counts[key] = all_counts.get(key, 0) + count
        
    except ValueError:
        continue

try:

    total_general = all_counts.pop(TOTAL_KEY)
    print(f"OPERADOR\tPORCENTAJE LLAMADAS")
    if total_general > 0:
        for key, subtotal in all_counts.items():
            percentage = (subtotal / total_general) * 100
            print(f"{key:<{8}}\t{f'{percentage:.2f}%':^{19}}")
            
except (KeyError, ZeroDivisionError):
    print("Error: No se encontró el total de llamadas.", file=sys.stderr)