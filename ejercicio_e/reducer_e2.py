
import sys

bottom_5 = []


top_5 = [] 

line_count = 0

for line in sys.stdin:
    line_count += 1
    line_stripped = line.strip()
    
    if line_count <= 5:
        bottom_5.append(line_stripped)
    
    top_5.append(line_stripped)
    if len(top_5) > 5:
        top_5.pop(0) 

print("--- 5 PEORES RADIO BASES (Peor Promedio QoE) ---")
for line in bottom_5:
    qoe, rbase = line.split('\t')
    print(f"Radio Base: {rbase}\tPromedio QoE: {qoe}")

print("\n--- 5 MEJORES RADIO BASES (Mejor Promedio QoE) ---")
if line_count > 5:
    for line in top_5:
        qoe, rbase = line.split('\t')
        print(f"Radio Base: {rbase}\tPromedio QoE: {qoe}")
else:
    print("(Menos de 6 radio bases en total)")