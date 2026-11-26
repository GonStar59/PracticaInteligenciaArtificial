import Constantes
from datetime import datetime, time, timedelta

def formato_desde_nodo(nodo,andarAntes,andarDespues,avisos=None):
    if nodo is None:
        return None

    # Reconstruimos el camino desde la meta hasta el origen siguiendo los anteriores
    transbordos = 0
    estaciones = []
    listaInfo = []
    listaInfo.append({"lista":[]})
    cursor = nodo
    inicio = datetime.combine(Constantes.DIA_SALIDA, time.min) + timedelta(minutes=Constantes.TIEMPO_DE_SALIDA)
    while cursor is not None:

        tramoActualDict = listaInfo[0]
        tramoActual = tramoActualDict["lista"]

        if(len(tramoActual)==0):
            tramoActualDict["tipo"] = "tren"
            tramoActualDict["linea"] = cursor.linea
            tramoActualDict["horaLlegada"] = inicio +timedelta(minutes=cursor.g)


        tramoActual.insert(0,cursor)

        if cursor.anterior is None or (cursor.id == cursor.anterior.id) :
            #es un trasborod lo que viene ahora o se acabo
            if cursor.anterior is not None:
                #insertar la info del tranbordo
                transbordos += 1
                transbordoDict = {}
                transbordoDict["tiempo"] = cursor.g - cursor.anterior.g
                transbordoDict["tipo"] = "transbordo"
                listaInfo.insert(0,transbordoDict)
                #nuevalista para sigientes ejecuciones
                listaInfo.insert(0,{"lista":[]})
            
            
            #hacer calculos finales del tramo actual
            minsalida = cursor.g
            if(len(tramoActual)>1):
                ultimo = tramoActual[1]
                minsalida=ultimo.g-Constantes.GRAFO[cursor][ultimo]["weight"]

            horaSalida = inicio+timedelta(minutes=minsalida)   
            tramoActualDict["horaSalida"] = horaSalida
            tiempoTramo = tramoActual[-1].g-minsalida
            tramoActualDict["tiempoTramo"] = tiempoTramo

        
        estaciones.insert(0, cursor)
        cursor = cursor.anterior

    if(andarAntes != 0 ):
        transbordoDict = {}
        transbordoDict["tiempo"] = andarAntes
        transbordoDict["horaSalida"] = listaInfo[0]["horaSalida"]-timedelta(minutes=andarAntes)
        transbordoDict["tipo"] = "andar"
        listaInfo.insert(0,transbordoDict)
    
    if(andarDespues != 0 ):
        transbordoDict = {}
        transbordoDict["tiempo"] = andarDespues
        transbordoDict["tipo"] = "andar"
        listaInfo.append(transbordoDict)
     

    camino = []
    for estacion in estaciones:
        camino.append({"id": estacion.id, "linea": estacion.linea})

    return {
        "camino": camino,
        "coste": float(nodo.g),  # tiempo real en minutos
        "costeConCambios": nodo.g +andarDespues +andarAntes,
        "transbordos": transbordos,
        "listaInfo": listaInfo,
        "hora_salida": listaInfo[0]["horaSalida"],  # datetime de salida del origen
        "hora_llegada": inicio + timedelta(minutes=nodo.g+andarDespues),         # datetime de llegada al destino
        "avisos": list(avisos) if avisos else []
    }