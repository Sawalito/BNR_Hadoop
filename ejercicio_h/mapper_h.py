
import sys

for Line in sys.stdin:
  Data = Line.strip().split(",")
  if len(Data) == 10:
    Fecha,IdDisp,tipoDisp,mOS,MNO,IdRbase,Lat,Lon,GoS,QoE = Data
    if int(tipoDisp)<10:
      print ("0"+tipoDisp,"\t",1)
    else:
      print (tipoDisp,"\t",1)