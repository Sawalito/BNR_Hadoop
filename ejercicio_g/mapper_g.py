import sys

TOTAL_KEY = "__TOTAL__"

for line in sys.stdin:
    data = line.strip().split(",")
    
    if len(data) == 10:
        try:
            key = data[4]
            
            print(f"{key}\t1")
            
            print(f"{TOTAL_KEY}\t1")
            
        except ValueError:
            continue