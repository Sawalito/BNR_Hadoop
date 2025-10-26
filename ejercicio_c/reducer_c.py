import sys

lista = [0]*5

for line in sys.stdin:
    

    dataIn = line.strip().split("\t")

    if len(dataIn) != 2:
    # Hay algo raro, ignora esta linea.
        continue
    clave,valor = dataIn
    clv = int(clave)
    val = int(valor)
    lista[clv-1]+=val


for i in range(5):
    print(i+1,end="")
    for j in range(lista[i]):
        print("#",end="")
    print("\n")


