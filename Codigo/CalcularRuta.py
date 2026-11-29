from functools import partial
from Algoritmo import A_estrella
import Constantes
from Gaccesible import gAccesible
from Ggeneral import conseguirG
from Gtransbordos import gTransbordosPenalizados
import math
from datetime import datetime, time, timedelta
from formato_desde_nodo import formato_desde_nodo as fdn


def calcular_ruta(origen_id , destino_id, opciones):

    #Obtener una estacion de salida
    origen = next(iter(Constantes.ESTACIONES[origen_id].values()))
    destino = next(iter(Constantes.ESTACIONES[destino_id].values()))

    gDar = conseguirG

    accesible = opciones["accesibilidad_cliente"]
    penalizarTransbordos = opciones["evitar_trasbordos"]
    tiempo_andandoInicio = 0
    tiempo_andandoFinal = 0
    avisos = []
    
    if accesible:
        #Comprobaciones necesarias si estamos aqui
        #En el caso en el que el inicio, la meta o ambas no sean accesibles, vamos a tener que dar una ruta alternativa usando otros medios de transporte
            # y elegir un nuevo inicio, una nueva meta o ambas
        if not origen.accesible:
            # Buscamos la estación más cercana en metros a la estación inicial
            nuevoInicio, tiempo_andandoInicio = estacionMasCercana(origen)
            tiempo_andandoInicio = math.ceil(tiempo_andandoInicio)
            avisos.append(f"La estación __{origen.nombre}__ no es accesible, desplacese hasta la estación __{nuevoInicio.nombre}__ con un transporte alternativo para comenzar su viaje")
            origen = nuevoInicio
        if not destino.accesible:
            nuevaMeta, tiempo_andandoFinal = estacionMasCercana(destino)
            tiempo_andandoFinal = math.ceil(tiempo_andandoFinal)
            avisos.append(f"La estación __{destino.nombre}__ no es accesible, desplacese desde la estación __{nuevaMeta.nombre}__ con un transporte alternativo para finalizar su viaje")
            destino = nuevaMeta


        
        gDar = gAccesible

    if penalizarTransbordos:

        gDar = partial(gTransbordosPenalizados,conseguirG=gDar)
        
    if opciones["llegar_antes"]:
        def calcularA_estrella(origen, destino, dia, hora, conseguirG):
            Constantes.setDSalida(dia)
            Constantes.setTSalida(hora - tiempo_andandoFinal)
            return(A_estrella(origen, destino, conseguirG))

        # Primera estimación con getH, retrocedo iterativamente despues
        tiempo_antes = math.floor(origen.getH(destino))
        nodo = calcularA_estrella(origen, destino, opciones["dia_salida"], opciones["hora_salida"] - tiempo_antes, gDar)
        if nodo is None:
            return None

        tiempo_llegada = nodo.g
        while (tiempo_llegada > tiempo_antes):
            tiempo_antes = tiempo_llegada
            nodo = calcularA_estrella(origen, destino, opciones["dia_salida"], opciones["hora_salida"] - tiempo_antes, gDar)
            if nodo is None:
                return None
            tiempo_llegada = nodo.g

        nodoFinal = nodo
    else :
        Constantes.setDSalida(opciones["dia_salida"])
        Constantes.setTSalida(opciones["hora_salida"]+tiempo_andandoInicio)#estimacion de cuandos e sale realmente si se va en silla de ruedas
        nodoFinal = A_estrella(origen, destino, gDar)


    #Devolver lo necesario para dibujarlo
    return fdn(nodoFinal,tiempo_andandoInicio,tiempo_andandoFinal, avisos)



def estacionMasCercana(origen):
    temp = float('inf')
    estacionCercana = None
    for porLinea in Constantes.ESTACIONES.values(): # Para cada una de las posibles lineas
        for estacion in porLinea.values(): # Para cada estacion de esa linea 
            temp_nuevo = estacion.getH(origen)
            if estacion.accesible and temp_nuevo < temp:
                temp = temp_nuevo
                estacionCercana = estacion
    return (estacionCercana , (temp*Constantes.VELOCIDAD_MAXIMA /60)*(2000/60))
