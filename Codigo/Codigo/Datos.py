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

