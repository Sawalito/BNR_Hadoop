import sys

for Line in sys.stdin:
  Data = Line.strip().split(",")
  if len(Data) == 10:
    Fecha,IdDisp,tipoDisp,mOS,MNO,IdRbase,Lat,Lon,GoS,QoE = Data
    if int(tipoDisp)<10:
      print (f"{IdRbase}\t1")