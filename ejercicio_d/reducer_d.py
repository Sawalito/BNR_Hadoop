import sys

total_general=0
total_prob=0
sum_total=0
sum_prob=0
probAnt = None

for line in sys.stdin:
    try:
        data = line.strip().split("\t")
        probAct, valor_str = data
        valor = int(valor_str)
        sum_total+=valor
        total_general+=1
    except(ValueError,IndexError):
        continue
    if probAct and probAct != probAnt:
        if probAnt is None:
            pass
        elif total_prob != 0:
            print(f"{probAnt}\t{sum_prob/total_prob}")
            total_prob=0
            sum_prob = 0
    sum_prob+=valor
    total_prob+=1
    probAnt = probAct
print(f"{probAnt}\t{sum_prob/total_prob}")

try:
    print(f"Promedio general:{sum_total/total_general}")
except ZeroDivisionErro:
    pass


        

