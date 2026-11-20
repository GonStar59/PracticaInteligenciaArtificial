from Estacion import Estacion
import networkx as nx
import Constantes
import json




def obtenerRuta():
    #obtener los datos sin dibujar ningun grafo para mejor eficienta de la interfaz
    ruta = Informacion/INFO_JSON
    with open(ruta,"r",encoding='utf-8') as datos:
        informacion = json.load(datos)
    for estaciones in informacion["estaciones"].values():
    nuevaEstacion =  Estacion(estaciones["nombre"],estaciones["linea"],estaciones["id"],estaciones["coordenadas"]["latitud"],estaciones["coordenadas"]["longitud"],estaciones["accesibilidad"])
    lista=ESTACIONES.get(nuevaEstacion.id)
    if lista == None:
        nuevalista={}
        nuevalista[nuevaEstacion.lineas]=nuevaEstacion
        ESTACIONES[nuevaEstacion.id]=nuevalista
    else:
        lista[nuevaEstacion.lineas]=nuevaEstacion

for conexiones in informacion["Conexiones"].values():
    salida=ESTACIONES[conexiones["salida"]][conexiones["salidaLinea"]]
    llegada=ESTACIONES[conexiones["destino"]][conexiones["destinoLinea"]]
    #Se añaden todas las conexiones  ya que en el algoritmo de busqueda se deberían haber filtrado ya las condiciones puestas
    GRAFO.add_edge(salida,llegada, weight=conexiones["peso"], tiempoHastaAqui=conexiones["TiempoHastaAqui"] )
