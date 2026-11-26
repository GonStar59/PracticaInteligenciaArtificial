
from Main import setConstantes
import math
import Constantes
from datetime import datetime, date, time, timedelta
from CalcularRuta import calcular_ruta

setConstantes()

final = calcular_ruta(1,20,
{
    "accesibilidad_cliente": False,
    "hora_salida": 7*60,
    "dia_salida": date.min,
    "evitar_trasbordos": False,
    "llegar_antes": False
})
cursor = final
camino = []

while(cursor != None):
     camino.insert(0,cursor)
     cursor = cursor.anterior

print("salida a las: ",datetime.combine(Constantes.DIA_SALIDA,time.min)+timedelta(minutes=Constantes.TIEMPO_DE_SALIDA) )
for estaciones in camino:
    
     print(estaciones, estaciones.g)
print("llegada a las: ",datetime.combine(Constantes.DIA_SALIDA,time.min)+timedelta(minutes=Constantes.TIEMPO_DE_SALIDA+final.g) )

print(math.inf)
print(math.inf*0)

print((2-4)%24)

for i in range(60):
     #coger el siguiente tren 
    normalizar = i
    normalizar = normalizar*2
    tiempoHastaSiguienteTren = (-normalizar % 15 ) //2
    print("num:",i ,"-", tiempoHastaSiguienteTren)
    