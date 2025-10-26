#!/usr/local/bin/python3

# Mapper: solución del TP2.1a: Porcentaje en el mercado de los tipos de dispositivo.

# Selecciona campos del archivo CSV: RegQoE100
# El formato de cada linea es:
# Fecha hora,IdDisp,TipoDisp,mOS,MNO,IdRadioBase,Lat,Long,GoS,QoE
#
# Este filtro toma una linea de entrada de diez elementos,
# desde stdin, selecciona uno de ellos (tipoDisp) y lo entrega en 
# stdout en el formato:
#     <key,value>
# separando cada valor por tab (tabulador). 
# 

import sys

for Line in sys.stdin:
  Data = Line.strip().split(",")
  if len(Data) == 10:
    Fecha,IdDisp,tipoDisp,mOS,MNO,IdRbase,Lat,Lon,GoS,QoE = Data
    if int(tipoDisp)<10:
      print ("0"+tipoDisp,"\t",1)
    else:
      print (tipoDisp,"\t",1)

