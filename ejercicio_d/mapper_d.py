import sys

for line in sys.stdin:
    data = line.strip().split(",")
    Fecha,IdDisp,tipoDisp,mOS,MNO,IdRbase,Lat,Lon,GoS,QoE = data
    print(f"{int(MNO)%10}\t{QoE}")