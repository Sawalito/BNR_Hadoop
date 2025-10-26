import sys

current_rbase = None
current_sum_qoe = 0.0
current_count = 0

for line in sys.stdin:
    try:
        rbase, qoe_str = line.strip().split('\t')
        qoe = float(qoe_str)
    except ValueError:
        continue

    if current_rbase == rbase:
        current_sum_qoe += qoe
        current_count += 1
    else:
        if current_rbase and current_count > 0:
            avg_qoe = current_sum_qoe / current_count
            print(f"{avg_qoe}\t{current_rbase}")
        
        current_rbase = rbase
        current_sum_qoe = qoe
        current_count = 1

if current_rbase and current_count > 0:
    avg_qoe = current_sum_qoe / current_count
    print(f"{avg_qoe}\t{current_rbase}")

    