import Constantes
from datetime import datetime, time, timedelta


def formato_desde_nodo(nodo,andarAntes,andarDespues,avisos=None):
    if nodo is None:
        return None

    # Reconstruimos el camino desde la meta hasta el origen siguiendo los anteriores
    nombresRutas = {
        1 : ("Talleres "," Exposición"),
        2 : ("Sendero "," Zaragoza"),
        3 : ("Zaragoza "," Hospital Metropilitano")
    }
    resumen = ""
    transbordos = 0
    listaInfo = []
    camino = []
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

            color = Constantes.colores_lineas[cursor.linea] 
            resumen = f':material/subway: :small[:color[L{cursor.linea}]{{foreground="black" background="{color}"}}]'   + resumen
            if cursor.anterior is not None:
                resumen = " :material/arrow_forward_ios:" + resumen
                #insertar la info del tranbordo
                transbordos += 1
                transbordoDict = {}
                transbordoDict["tiempo"] = cursor.g - cursor.anterior.g
                transbordoDict["tipo"] = "transbordo"
                listaInfo.insert(0,transbordoDict)
                resumen = ' :material/arrow_forward_ios: :material/subway_walk: '+ resumen
                #nuevalista para sigientes ejecuciones
                listaInfo.insert(0,{"lista":[]})
            
            
            #hacer calculos finales del tramo actual
            
            

            primeraP,ultimaP = nombresRutas[cursor.linea]

            minsalida = cursor.g
            if(len(tramoActual)>1):
                ultimo = tramoActual[1]
                minsalida=ultimo.g-Constantes.GRAFO[cursor][ultimo]["weight"]

                id1 = cursor.id
                id2 = ultimo.id
                
                if(cursor.linea == 3 and id1 == 14 ):
                    id1=33.5
                
                if(cursor.linea == 3 and id2 == 14 ):
                    id2=33.5
                
                if(cursor.linea == 2 and id1 == 12 ):
                    id1=27.5
                
                if(cursor.linea == 2 and id2 == 12 ):
                    id2=27.5

                
                
                if(id1>id2):
                    aux= primeraP
                    primeraP = ultimaP
                    ultimaP = aux

               
            
            tramoActualDict["ruta"] = primeraP +"-"+ultimaP
            horaSalida = inicio+timedelta(minutes=minsalida)   
            tramoActualDict["horaSalida"] = horaSalida
            tiempoTramo = tramoActual[-1].g-minsalida
            tramoActualDict["tiempo"] = tiempoTramo

        
        camino.insert(0, {"id": cursor.id, "linea": cursor.linea})
        cursor = cursor.anterior

    if(andarAntes != 0 ):
        transbordoDict = {}
        transbordoDict["tiempo"] = andarAntes
        transbordoDict["horaSalida"] = listaInfo[0]["horaSalida"]-timedelta(minutes=andarAntes)
        transbordoDict["tipo"] = "andar"
        resumen = ':material/directions_walk: :material/arrow_forward_ios: '+ resumen
        listaInfo.insert(0,transbordoDict)
    
    if(andarDespues != 0 ):
        transbordoDict = {}
        transbordoDict["tiempo"] = andarDespues
        transbordoDict["tipo"] = "andar"
        resumen = resumen +' :material/arrow_forward_ios: :material/directions_walk:'
        listaInfo.append(transbordoDict)
     
    return {
        "camino": camino,
        "coste": float(nodo.g),  # tiempo real en minutos
        "costeConCambios": nodo.g +andarDespues +andarAntes,
        "transbordos": transbordos,
        "listaInfo": listaInfo,
        "hora_salida": listaInfo[0]["horaSalida"],  # datetime de salida del origen
        "hora_llegada": inicio + timedelta(minutes=nodo.g+andarDespues),         # datetime de llegada al destino
        "avisos": list(avisos) if avisos else [],
        "resumen": resumen
    }