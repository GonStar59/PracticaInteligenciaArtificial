from Estacion import Estacion
import matplotlib.pyplot as plt
import networkx as nx
from Constantes import INFO_JSON,ESTACIONES,GRAFO,VELOCIDAD_MAXIMA, setVelMax ,setTSalida,ACCESIBLE
import json

#Obtener toda la infomacion de el json



ruta = INFO_JSON
with open(ruta,"r",encoding='utf-8') as datos:
    informacion = json.load(datos)

for estaciones in informacion["estaciones"].values():
    nuevaEstacion =  Estacion(estaciones["nombre"],estaciones["linea"],estaciones["id"],estaciones["coordenadas"]["latitud"],estaciones["coordenadas"]["longitud"],estaciones["accesibilidad"])
    lista=ESTACIONES.get(nuevaEstacion.id)
    if lista == None:
        nuevalista={}
        nuevalista[nuevaEstacion.linea]=nuevaEstacion
        ESTACIONES[nuevaEstacion.id]=nuevalista
    else:
        lista[nuevaEstacion.linea]=nuevaEstacion


for conexiones in informacion["Conexiones"].values():
    salida=ESTACIONES[conexiones["salida"]][conexiones["salidaLinea"]]
    llegada=ESTACIONES[conexiones["destino"]][conexiones["destinoLinea"]]
    #ademas si quitas las conexiones donde la estacion no es accesible el metro sigue teniend que pasar por aqui no se pueden quitar
    #accesible puede cambiar durante el programa o almenos esa es la idea la idea seria combrobar esat cosas cuando vas a llama a A no feura de A
    # if not ACCESIBLE or salida.id != llegada.id or salida.accesible: #Si la opcion de accesibilidad está activida 
    #                                                                 # solo crea aquellas aristas que no son transbordos o los transbordos accesibles
    GRAFO.add_edge(salida,llegada, weight=conexiones["peso"], tiempoHastaAqui=conexiones["TiempoHastaAqui"] )


setVelMax(informacion["tren"]["velocidadMax"])

pos = {node: (node.longitud, node.latitud) for node in GRAFO.nodes()}

plt.figure(figsize=(10, 6))
nx.draw(GRAFO, pos=pos,with_labels=True)
plt.show()


#nx.spring_layout(GRAFO, weight='weight')
#nx.draw(GRAFO,with_labels=True,)  
#plt.draw() 
#plt.show()
#plt.savefig('Grafo.png')