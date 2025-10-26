#!/usr/local/bin/python3

# Reducer: solución del TP2.1a: Porcentaje en el mercado de los tipos de dispositivo.

# Toma datos, desde stdin, con formato: <key \t val> y los procesa.
# Como val solo es "1" para la ocurrencia de un tipoDisp,
# el procesamiento simplemente es ir acumulando por tipoDisp
# y al final, calcular e imprimir los porcentajes.
# 
# Los datos deben llegar ordenados por tipoDisp.

import sys

#Preparación de variables.
acumulados = 0
total = 0
dispAnt = None
totalDisp = [0 for i in range(12)]
i = 1

#Lee cada línea de datos.
for line in sys.stdin:
  dataIn = line.strip().split("\t")
  if len(dataIn) != 2:
    # Hay algo raro, ignora esta linea.
    continue

  dispActual, valorActual  = dataIn

  #Cuando cambia el tipoDisp, guarda los acumulados del tipoDisp actual.
  if dispAnt and dispAnt != dispActual:
    totalDisp[i] = acumulados
    total += acumulados
    i += 1
    dispAnt = dispActual
    acumulados = 0

  dispAnt = dispActual
  acumulados += 1			#Va acumulando para el tipoDisp actual.

#Guarda el acumulado del último tipoDisp.
if dispAnt:
  totalDisp[i] = acumulados
  total += acumulados

#calcula e imprime los porcentajes.
for i in range(1,12):
  print (i, "\t", totalDisp[i]/total*100,"%")


