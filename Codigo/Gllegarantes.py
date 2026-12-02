from datetime import datetime,date,time,timedelta

import Constantes 

def conseguirG(actual, nuevo):
    # Devuelve lo que hay que sumarle al G del anterior, es el tiempo que se tarda desde actual hasta nuevo en minutos
    # Utilizamos los transbordos y la información que tenemos recopilada para tener en cuenta cuando pasa el tren y otros detalles
    # Si estás ya en el tren no tienes que esperar a que pase

    if(actual == nuevo):
        return 0

    if actual.id == nuevo.id: # Tenemos que hacer transbordo, hay que bajar y esperar al siguiente tren
        return Constantes.GRAFO[nuevo][actual]["weight"]  #Tiempo del transbordo 

    #En el resto de casos ya estamos dentro del tren, así que no hay que esperar

    #Obtener cuanto se tarda en llegar a la siguiente estacion
    #Buscamos simepre cuando pasa el sigiente tren y como todos los nuemeros son enteros no hay errores de redondeo
    #Si ya estás en el tren el tiempo al siguente tren es 0 
    #Como la complejidad es contante tampoco pasa mucho por hacerlo cada vez
    tiempoTranscurrido = esperarTren(actual,nuevo,actual.g) #Tiempo que hay que esperar al tren en la estacion actual
    tiempoTranscurrido += Constantes.GRAFO[nuevo][actual]["weight"] #Tiempo que se tarda en llegar a la siguiente estación

    return tiempoTranscurrido

def esperarTren(paradaSalida, paradaDestino, tiempoTranscurrido):
    # Hora actual
    horaActual = getHoraActual(tiempoTranscurrido) 

    # En la linea 1, si el id sube es que vamos hacia Exposición, si no, hacia Talleres
    # En la linea 2, si crece vamos hacia General, si no, hacia Sendero. Como comparte el id con uno de la linea 1, tendrá el id de la linea 1, así que lo cambiamos momentaneamente para que esté bien colocado
    # En la linea 3,  si crece es hacia Hospital sino hacia General Zaragoza
    # Pero de esto dejamos que se encarge el grafo
    tiempoHastaAqui = Constantes.GRAFO[paradaDestino][paradaSalida]["tiempoHastaAqui"]+Constantes.GRAFO[paradaDestino][paradaSalida]["weight"] # Tiempo que tardamos entre parada de salida y parada de destino

    # Obtener en qué intervalo de trenes estamos y cuando pasa el siguiente tren
    if paradaSalida.linea == 1:
        devolver = esperarLinea1(horaActual,tiempoHastaAqui)
    else:#la linea 2 y la 3 son realmente la misma en este caso
        devolver = esperarLinea2y3(horaActual,tiempoHastaAqui)

    return devolver



def esperarLinea1(horaActual,tiempoHastaAqui):
    #La función calcula cuánto hay que esperar al tren en la estacion y devuelve el tiempo que hay que esperara en min 

    fechaPorEstacion = restarHoras(horaActual,tiempoHastaAqui) #Hora que es en la estación de salida 
    dia = fechaPorEstacion.day
    mes = fechaPorEstacion.month
    horaPorEstacion = fechaPorEstacion.hour*60+fechaPorEstacion.minute
    weekday = fechaPorEstacion.date().weekday()
    if(weekday == 6 or weekday == 5):
        #En los fines de semana tiene los mismos horarios que la linea 2 o 3
        return esperarLinea2y3(horaActual,tiempoHastaAqui)

    navidad = False
    horaInicio = 5*60
    horafin = (23*60+55)
    if mes == 12 and ( dia == 24 or dia == 31):
        navidad = True
        horafin = 22*60+30

    if (mes == 12 and dia == 25) or (mes == 1 and dia == 1):
        horaInicio = 7*60

    
    #Pasa alrededor de cada 5 minutos en hora punta y alrededor de cada 7 en hora no punta y el ultimo tren esta fijo
    
    if horaPorEstacion >= horaInicio and horaPorEstacion < 10*60:#cada 5 min el tren
        #coger el anterior tren
        normalizar = horaPorEstacion - horaInicio # Tiempo entre el incio de la franja horaria y la horaPorEstación
        tiempoHastaSiguienteTren = (normalizar % 5) 
        # (-normalizar % 5) da 0 si normalizar multiplo de 5 y sino da 5-(normalizar%5)

    elif horaPorEstacion >= 10*60 and horaPorEstacion < (14*60+30):#Cada 7,5 min el tren. Hay que hacer un poco de redondeo pero que cuadre y no falle y te diga que esperes cuando no toca

        #Coger el tren anterior
        normalizar = horaPorEstacion - 10*60
        normalizar = (normalizar+8)*2
        tiempoHastaSiguienteTren = (normalizar % 15)//2

    elif horaPorEstacion >= (14*60+30) and horaPorEstacion <= (22*60+30):#Cada 5 min el tren. Esto se incluye para que los días que termina a esta hora puedas coger el último
        #Coger el anterior tren
        normalizar = horaPorEstacion - (14*60+30)
        tiempoHastaSiguienteTren = (normalizar % 5)
    elif horaPorEstacion > (22*60+30) and horaPorEstacion < (23*60+45) and not navidad :#Cada 7,5 min el tren
        #Coger el tren anterior 
        normalizar = horaPorEstacion - (22*60+30)
        normalizar = (normalizar+8)*2
        tiempoHastaSiguienteTren = (normalizar % 15)//2

    elif horaPorEstacion >= (23*60+45) and horaPorEstacion <= (23*60+55) and not navidad:#Cada 10 min el tren. El ultimo tren llega a la estacion final alrededor de y media y a y 31 es la hora de cierre 
        #Coger el tren anterior 
        normalizar = horaPorEstacion - (23*60+45)
        tiempoHastaSiguienteTren = (normalizar % 10)

    else:#Hasta las 5 o 7 de la mañana no hay trenes
        if horaPorEstacion > horafin:
            # Ya pasó el último tren de hoy: retrocedemos hasta el cierre de hoy
            tiempoHastaSiguienteTren = horaPorEstacion - horafin
        else:
            # Es de madrugada: retrocedemos hasta el último tren de ayer
            
            if horaInicio == 7*60:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (22*60+30))  # Último tren de ayer a las 22:30
            elif (weekday == 0 or weekday == 6) and not ((mes == 12 and dia == 26) or (mes == 1 and dia == 2)):
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (23*60+54))  # Último tren de ayer a las 23:54            
            else:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (23*60+55))  # Último tren de ayer a las 23:55
            

    return tiempoHastaSiguienteTren


def esperarLinea2y3(horaActual,tiempoHastaAqui):
    #La funcion que calcula cuánto hay que esperar al tren en la estacion y devuelve el tiempo que hay que esperar en min 
    fechaPorEstacion = restarHoras(horaActual,tiempoHastaAqui) #Hora que es en la estacion de salida 
    dia = fechaPorEstacion.day
    mes = fechaPorEstacion.month
    horaPorEstacion = fechaPorEstacion.hour*60+fechaPorEstacion.minute

    navidad = False
    horaInicio = 5*60
    horafin = (23*60+54)
    if mes == 12 and ( dia == 24 or dia == 31):
        navidad = True
        horafin = 22*60+30
    
    if (mes == 12 and dia == 25) or (mes == 1 and dia == 1):
        horaInicio = 7*60
        horafin = (23*60+55)
    #Pasa alrededor de cada 7 minutos el tren
    
    if horaPorEstacion >= horaInicio and horaPorEstacion <= horafin:#Cada 7 min el tren y de tal manera que el ultimo tren llega antes de y media
        #Coger el tren anterior
        normalizar = horaPorEstacion - horaInicio
        tiempoHastaSiguienteTren = (normalizar % 7)

    else:#Hasta las 5 de la mañana no hay trenes pero hay que coger el anterior que es el último del día anterior
        if horaPorEstacion > horafin:
            # Ya pasó el último tren de hoy: retrocedemos hasta el cierre de hoy
            tiempoHastaSiguienteTren = horaPorEstacion - horafin
        else:
            # Es de madrugada: retrocedemos hasta el último tren de ayer
            if horaInicio == 7*60:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (22*60+30))  # Último tren de ayer a las 22:30
            elif (mes == 12 and dia == 26) or (mes == 1 and dia == 2):
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (23*60+55))  # Último tren de ayer a las 23:55
            else:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (23*60+54))  # Último tren de ayer a las 23:54

    return tiempoHastaSiguienteTren
    

def getHoraActual(tiempo):
    # Restarle a la hora de inicio el tiempo transcurrido desde que salimos
    devolver = datetime.combine(Constantes.DIA_SALIDA,time.min)
    devolver = devolver + timedelta(minutes=-tiempo+Constantes.TIEMPO_DE_SALIDA)

    return devolver #Devolver la nueva fecha

def restarHoras(temp1, temp2):

    return temp1 - timedelta(minutes=temp2)