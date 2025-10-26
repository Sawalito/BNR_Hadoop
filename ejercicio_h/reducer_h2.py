import sys

top_3 = [] 

for line in sys.stdin:
    top_3.append(line.strip())
    
    if len(top_3) > 3:
        top_3.pop(0)

print("--- Los 3 dispositivos con más llamadas ---")
for line in top_3:
    count_str, disp = line.split('\t')
    count = int(count_str)
    print(f"Dispositivo: {disp}\tLlamadas: {count}")