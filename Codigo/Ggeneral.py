import Constantes
from Constantes import GRAFO

def conseguirG(actual, nuevo):
    # Devuelve lo que hay que sumarle al G del anterior, es el tiempo que se tarda desde la actual hasta nuevo en minutos
    # la idea seria tener en cuenta los transbordos y con la informacion que tenemos recolectada podemos tener en cuenta cuando pasa el tren y todo
    # Si estas ya en el tren no tienes que esperar a que pase etc etc etc

    if actual == nuevo:
        return 0

    if actual.id == nuevo.id: # Tenemos que hacer transbordo, hay que bajar y esperar al siguiente tren
        return GRAFO[actual][nuevo]["weight"]  #Tiempo del transbordo 

    # Si no, ya estamos dentro del tren, no hay que esperar 
    # Obtener cuanto se tarda en llegar a la siguiente estacion
    # Buscamos siempre cuando pasa el siguiente tren
    # Como la complejidad es contante tampoco pasa mucho por hacerlo cada vez
    g = esperarTren(actual,nuevo,actual.g) # Tiempo que hay que esperar al tren en la estacion actual (si ya estas en el tren el tiempo al siguente tren es 0)
    g += GRAFO[actual][nuevo]["weight"] # Le sumamos el tiempo que se tarda en llegar a la siguiente estacion

    return g

def esperarTren(paradaSalida, paradaDestino, tiempoTranscurrido):
    # Hora actual
    horaActual = getHoraActual(tiempoTranscurrido) 

    # En la linea 1, si el id sube es que vamos hacia exposicion, si no hacia talleres
    # En la linea 2, si crece vamos hacia General, si no hacia Sendero. Como comparte el id con uno de la linea 1 tiene el id de la linea 1 lo cambiamos momentaneamente para que este colocado
    # En la linea 3,  si crece es hacia hospital sino hacia General zaragoza
    # Pero de esto dejamos que se encarge el grafo
    tiempoHastaAqui = GRAFO[paradaSalida][paradaDestino]["tiempoHastaAqui"] # Tiempo que tardamos entre parada de salida y parada de destino

    # Obtener en que intervalo de trenes estamos y cuando pasa el siguiente tren
    if paradaSalida.linea == 1 or paradaSalida.linea == 2:
        devolver = esperarLinea1y2(horaActual,tiempoHastaAqui)
    else:
        devolver = esperarLinea3(horaActual,tiempoHastaAqui)
    return devolver



def esperarLinea1y2(horaActual,tiempoHastaAqui): # Es igual en ambas lineas
    horaPorEstacion = horaActual - tiempoHastaAqui # Hora a la que sale el tren que quieres coger desde su cabecera (primera estación de la línea)
    
    if horaPorEstacion >= 5*60 and horaPorEstacion < 10*60: # En esta franja horaria, las horas a las que sale el tren, son múltiplos de 10
        #coger el siguiente tren 
        normalizar = horaPorEstacion - 5*60 # Tiempo entre el incio de la franja horaria y la horaPorEstación
        tiempoHastaSiguienteTren = (-normalizar % 10) 
        # (-normalizar % 10) es equivalente a: a = normalizar mod 10, tiempoHastaSiguienteTren = 10 - a 

    elif horaPorEstacion >= 10*60 and horaPorEstacion < (14*60+30): # En esta franja horaria, las horas a las que sale el tren, son múltiplos de 15
        #coger el siguiente tren 
        normalizar = horaPorEstacion - 10*60
        tiempoHastaSiguienteTren = (-normalizar % 15)

    elif horaPorEstacion >= (14*60+30) and horaPorEstacion < (22*60+30): # En esta franja horaria, las horas a las que sale el tren, son múltiplos de 10
        #coger el siguiente tren 
        normalizar = horaPorEstacion - (14*60+30)
        tiempoHastaSiguienteTren = (-normalizar % 10)
    elif horaPorEstacion >= (22*60+30) and horaPorEstacion < (23*60+45): # En esta franja horaria, las horas a las que sale el tren, son múltiplos de 15
        #coger el siguiente tren 
        normalizar = horaPorEstacion - (22*60+30)
        tiempoHastaSiguienteTren = (-normalizar % 15)

    elif horaPorEstacion >= (23*60+45) and horaPorEstacion <= (23*60+55): # En esta franja horaria, las horas a las que sale el tren, son múltiplos de 10
        #coger el siguiente tren 
        normalizar = horaPorEstacion - (23*60+45)
        tiempoHastaSiguienteTren = (-normalizar % 10)

    else: #hasta las 5 de la mañana no hay trenes
        if horaPorEstacion > 23*60+55:
            tiempoHastaSiguienteTren = (24*60 - horaPorEstacion) + 5*60
        else:
            tiempoHastaSiguienteTren = 5*60 - horaPorEstacion

    return tiempoHastaSiguienteTren


def esperarLinea3(horaActual,tiempoHastaAqui):
    #implementar la funcion que calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 
    horaPorEstacion = horaActual - tiempoHastaAqui # Hora que es en la estacion de salida 
    
    if horaPorEstacion >= 5*60 and horaPorEstacion < (23*60+45): # En esta franja horaria, las horas a las que sale el tren, son múltiplos de 15
        #coger el siguiente tren 
        normalizar = horaPorEstacion - 5*60
        tiempoHastaSiguienteTren = (-normalizar % 15)

    elif horaPorEstacion >= (23*60+45) and horaPorEstacion <= (23*60+55): # En esta franja horaria, las horas a las que sale el tren, son múltiplos de 10
        #coger el siguiente tren 
        normalizar = horaPorEstacion - (23*60+45)
        tiempoHastaSiguienteTren = (-normalizar % 10)

    else: #hasta las 5 de la mañana no hay trenes
        if horaPorEstacion > 23*60+55:
            tiempoHastaSiguienteTren = (24*60 - horaPorEstacion) + 5*60
        else:
            tiempoHastaSiguienteTren = 5*60 - horaPorEstacion

    return tiempoHastaSiguienteTren
    

def getHoraActual(tiempo):
    # Sumarle a la hora de inicio el tiempo transcurrido desde que salimos
    return (Constantes.TIEMPO_DE_SALIDA + tiempo)%(24*60) # Devolvemos la hora actual en minutos del dia