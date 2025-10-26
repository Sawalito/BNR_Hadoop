import sys 

current_disp = None
current_count = 0
for line in sys.stdin:
    try:
        disp, count_str = line.strip().split('\t')
        count = int(count_str)
    except ValueError:
        continue

    if current_disp == disp:
        current_count += count
    else:
        if current_disp:
            if current_count<10:
                print(f"0{current_count}\t{current_disp}")
            else:
                print(f"{current_count}\t{current_disp}")
        current_disp = disp
        current_count = count

if current_disp:
    if current_count<10:
        print(f"0{current_count}\t{current_disp}")
    else:
        print(f"{current_count}\t{current_disp}")