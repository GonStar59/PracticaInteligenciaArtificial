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

    #en el resto de casos ya estamos dentro del tren no hay que esperar a por el 

    #obtener cuanto se tarda en llegar a la siguiente estacion
    #Buscamos simepre cuando pasa el sigiente tren como todos los nuemros son enteros no errores de redondeo asi que si ya esats en el tren el tiempo al siguente tren es 0 
    #Como la complejidad es contante tampoco pasa mucho por hacerlo cada vez
    tiempoTranscurrido = esperarTren(actual,nuevo,actual.g) #tiempo que hay que espero al tren en la estacion actual
    tiempoTranscurrido += Constantes.GRAFO[nuevo][actual]["weight"] #tiempo que se tardo en llegar a la siguiente estacion

    return tiempoTranscurrido

def esperarTren(paradaSalida, paradaDestino, tiempoTranscurrido):
    # Hora actual
    horaActual = getHoraActual(tiempoTranscurrido) 

    # En la linea 1, si el id sube es que vamos hacia exposicion, si no hacia talleres
    # En la linea 2, si crece vamos hacia General, si no hacia Sendero. Como comparte el id con uno de la linea 1 tiene el id de la linea 1 lo cambiamos momentaneamente para que este colocado
    # En la linea 3,  si crece es hacia hospital sino hacia General zaragoza
    # Pero de esto dejamos que se encarge el grafo
    tiempoHastaAqui = Constantes.GRAFO[paradaDestino][paradaSalida]["tiempoHastaAqui"]+Constantes.GRAFO[paradaDestino][paradaSalida]["weight"] # Tiempo que tardamos entre parada de salida y parada de destino

    # Obtener en que intervalo de trenes estamos y cuando pasa el siguiente tren
    if paradaSalida.linea == 1:
        devolver = esperarLinea1(horaActual,tiempoHastaAqui)
    else:#la linea 2 y la 3 son realmente la misma
        devolver = esperarLinea2y3(horaActual,tiempoHastaAqui)

    return devolver



def esperarLinea1(horaActual,tiempoHastaAqui): #es igual en ambas lineas
    #La funcion calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 

    fechaPorEstacion = restarHoras(horaActual,tiempoHastaAqui) #hora que es en la estacion de salida 
    dia = fechaPorEstacion.day
    mes = fechaPorEstacion.month
    horaPorEstacion = fechaPorEstacion.hour*60+fechaPorEstacion.minute
    weekday = fechaPorEstacion.date().weekday()
    if(weekday == 6 or weekday == 5):
        #en los findes tiene los mismo horarios q la linea 2 o 3
        return esperarLinea2y3(horaActual,tiempoHastaAqui)

    navidad = False
    horaInicio = 5*60
    horafin = (23*60+55)
    if mes == 12 and ( dia == 24 or dia == 31):
        navidad = True
        horafin = 22*60+30

    if (mes == 12 and dia == 25) or (mes == 1 and dia == 1):
        horaInicio = 7*60

    
    #Pasa alrededor de cada 5 minutos en hora punta y alredodror de cada 7 en hora no punta y el ultimo tren esta fijo
    
    if horaPorEstacion >= horaInicio and horaPorEstacion < 10*60:#cada 5 min el tren
        #coger el anterior tren
        normalizar = horaPorEstacion - horaInicio # Tiempo entre el incio de la franja horaria y la horaPorEstación
        tiempoHastaSiguienteTren = (normalizar % 5) 
        # (-normalizar % 5) da 0 si normalizar multiplo de 5 y sino da 5-(normalizar%5)

    elif horaPorEstacion >= 10*60 and horaPorEstacion < (14*60+30):#cada 7,5 min el tren se tiene que hacer un pcoo de redondeo pero que cuadre para q no falle y te diga el programa que esepres cuando no

        #coger el anterior tren
        normalizar = horaPorEstacion - 10*60
        normalizar = (normalizar+8)*2
        tiempoHastaSiguienteTren = (normalizar % 15)//2

    elif horaPorEstacion >= (14*60+30) and horaPorEstacion <= (22*60+30):#cada 5 min el tren incluido para que los dias que termina aqui puedas coger el ultimo
    #coger el anterior tren
        normalizar = horaPorEstacion - (14*60+30)
        tiempoHastaSiguienteTren = (normalizar % 5)
    elif horaPorEstacion > (22*60+30) and horaPorEstacion < (23*60+45) and not navidad :#cada 7,5 min el tren
        #coger el anterior tren 
        normalizar = horaPorEstacion - (22*60+30)
        normalizar = (normalizar+8)*2
        tiempoHastaSiguienteTren = (normalizar % 15)//2

    elif horaPorEstacion >= (23*60+45) and horaPorEstacion <= (23*60+55) and not navidad:#cada 10 min el tren el ultimo tren llega a la estacion final alrededor de y media a y 31  la hora de cierre 
        #coger el anterior tren 
        normalizar = horaPorEstacion - (23*60+45)
        tiempoHastaSiguienteTren = (normalizar % 10)

    else:#hasta las 5 o 7 de la mañana no hay trenesif horaPorEstacion > horafin:
        if horaPorEstacion > horafin:
            # Ya pasó el último tren de hoy: retrocedemos hasta el cierre de hoy
            tiempoHastaSiguienteTren = horaPorEstacion - horafin
        else:
            # Es de madrugada: retrocedemos hasta el último tren de ayer
            
            if horaInicio == 7*60:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (22*60+30))  # Último tren de ayer a las 22:30
            elif weekday == 0 or weekday == 6:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (23*60+54))  # Último tren de ayer a las 23:54            
            else:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (23*60+55))  # Último tren de ayer a las 23:55
            

    return tiempoHastaSiguienteTren


def esperarLinea2y3(horaActual,tiempoHastaAqui):
    #implementar la funcion que calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 
    fechaPorEstacion = restarHoras(horaActual,tiempoHastaAqui) #hora que es en la estacion de salida 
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
    #Pasa alrededor de cada 7 minutos el tren unidaos la linea 2 y 3 
    
    if horaPorEstacion >= horaInicio and horaPorEstacion <= horafin:#cada 7 min el tren y de tal manera que el ultimo tren llega antes de y media
        #coger el anterior tren
        normalizar = horaPorEstacion - horaInicio
        tiempoHastaSiguienteTren = (normalizar % 7)

    else:#hasta las 5 de la mañana no hay trenes pero hay que coger el anterior que es el ultimo del dia anterior
        if horaPorEstacion > horafin:
            # Ya pasó el último tren de hoy: retrocedemos hasta el cierre de hoy
            tiempoHastaSiguienteTren = horaPorEstacion - horafin
        else:
            # Es de madrugada: retrocedemos hasta el último tren de ayer
            if horaInicio == 7*60:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (22*60+30))  # Último tren de ayer a las 22:30
            else:
                tiempoHastaSiguienteTren = horaPorEstacion + (24 * 60 - (23*60+54))  # Último tren de ayer a las 23:54

    return tiempoHastaSiguienteTren
    

def getHoraActual(tiempo):
    # restarle a la hora de inicio el tiempo transcurrido desde que salimos
    devolver = datetime.combine(Constantes.DIA_SALIDA,time.min)
    devolver = devolver + timedelta(minutes=-tiempo+Constantes.TIEMPO_DE_SALIDA)

    return devolver #devolver la nueva fecha

def restarHoras(temp1, temp2):

    return temp1 - timedelta(minutes=temp2)