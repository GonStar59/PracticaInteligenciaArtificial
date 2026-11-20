from Estacion import Estacion
import networkx as nx
import Constantes
import json




def obtenerRuta():
    #obtener los datos sin dibujar ningun grafo para mejor eficienta de la interfaz
    ruta = Constantes.INFO_JSON
    with open(ruta,"r",encoding='utf-8') as datos:
        informacion = json.load(datos)
    for estaciones in informacion["estaciones"].values():
        nuevaEstacion =  Estacion(estaciones["nombre"],estaciones["linea"],estaciones["id"],estaciones["coordenadas"]["latitud"],estaciones["coordenadas"]["longitud"],estaciones["accesibilidad"])
        lista=Constantes.ESTACIONES.get(nuevaEstacion.id)
        if lista == None:
            nuevalista={}
            nuevalista[nuevaEstacion.linea]=nuevaEstacion
            Constantes.ESTACIONES[nuevaEstacion.id]=nuevalista
        else:
            lista[nuevaEstacion.linea]=nuevaEstacion

    for conexiones in informacion["Conexiones"].values():
        salida=Constantes.ESTACIONES[conexiones["salida"]][conexiones["salidaLinea"]]
        llegada=Constantes.ESTACIONES[conexiones["destino"]][conexiones["destinoLinea"]]
        #Se añaden todas las conexiones  ya que en el algoritmo de busqueda se deberían haber filtrado ya las condiciones puestas
        Constantes.GRAFO.add_edge(salida,llegada, weight=conexiones["peso"], tiempoHastaAqui=conexiones["TiempoHastaAqui"] )
