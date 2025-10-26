#!/usr/bin/env python3
import sys

current_rbase = None
current_sum = 0

for line in sys.stdin:
    try:
        rbase, val_str = line.strip().split()
        val = int(val_str) 
    except ValueError:
        continue
    
    if current_rbase == rbase:
        current_sum += val
    else:
        if current_rbase is not None:
            print(f"{current_sum}\t{current_rbase}")
        
        current_rbase = rbase
        current_sum = val 


if current_rbase is not None:
    print(f"{current_sum}\t{current_rbase}")