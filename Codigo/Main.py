from Estacion import Estacion
from Constantes import INFO_JSON,ESTACIONES,GRAFO,VELOCIDAD_MAXIMA,TRANSBORDOS
import json

#Obtener toda la infomacion de el json



ruta = INFO_JSON
with open(ruta,"r",encoding='utf-8') as datos:
    informacion = json.load(datos)

for estaciones in informacion["estaciones"].values():
    nuevaEstacion =  Estacion(estaciones["nombre"],estaciones["linea"],estaciones["id"],estaciones["coordenadas"]["latitud"],estaciones["coordenadas"]["longitud"],True)
    lista=ESTACIONES.get(nuevaEstacion.id)
    if lista == None:
        nuevalista={}
        nuevalista[nuevaEstacion.lineas]=nuevaEstacion
        ESTACIONES[nuevaEstacion.id]=nuevalista
    else:
        lista[nuevaEstacion.lineas]=nuevaEstacion


for conexiones in informacion["Conexiones"]:
    GRAFO.add_edge(ESTACIONES[conexiones["salida"]][conexiones["salidaLinea"]],ESTACIONES[conexiones["destino"]][conexiones["destinoLinea"]], weigth=conexiones["peso"], tiempoHastaAqui=conexiones["TiempoHastaAqui"] )

VELOCIDAD_MAXIMA = informacion["tren"]["velocidadMax"]

for transbordos in informacion["transbordos"]:
    TRANSBORDOS[transbordos["de"]][transbordos["a"]]=transbordos["tiempo"]

    