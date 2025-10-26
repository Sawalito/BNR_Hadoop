import sys

NUM_COLUMNAS = 5

def lista_zero():
    return [0] * NUM_COLUMNAS

def print_row(device, counts, total):
    if device is None:
        return
        
    print(f"{device}\t", end="")
    
    if total == 0:
        for _ in range(NUM_COLUMNAS):
            print("0.0%\t", end="")
    else:
        for i in counts:
            percentage = round(i * 100 / total, 1)
            print(f"{percentage}%\t", end="")
    
    print()

texto = "operador"
print(f"{texto:^{4 + (NUM_COLUMNAS * 6)}}") 
print(f"dis\t", end="")
for i in range(NUM_COLUMNAS):
    print(f"{i+1}\t", end="")
print()

current_disp = None
current_counts = lista_zero()
current_total = 0

for line in sys.stdin:
    try:
        data = line.strip().split("\t")
        clave, valor_str = data
        dispActual, mno_str = clave.split("-")
        
        valor = int(valor_str)
        mno_index = int(mno_str) - 1 

    except (ValueError, IndexError):
        continue

    if current_disp and current_disp != dispActual:
        print_row(current_disp, current_counts, current_total)
        current_counts = lista_zero()
        current_total = 0

    if 0 <= mno_index < NUM_COLUMNAS:
        current_counts[mno_index] += valor
        current_total += valor

    current_disp = dispActual

print_row(current_disp, current_counts, current_total)
