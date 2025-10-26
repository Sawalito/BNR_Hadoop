import sys

lista = []
for line in sys.stdin:
    lista.append(line)

    if len(lista) > 3:
        lista.pop(0)

print("--- Los 3 dispositivos con más llamadas ---")
for line in lista:
    count_str, IdRbase = line.strip().split('\t')
    count = int(count_str)
    print(f"Id Base: {IdRbase}\tTráfico: {count}")