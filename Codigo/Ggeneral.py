from Codigo.Constates import GRAFO, TIEMPO_DE_SALIDA, TRANSBORDOS 

def conseguirG(actual, nuevo):
    #devuelve lo que hay que sumarle al G del anterior el tiempo que se tarda desde la actual hasta aqui en minutos
    # IMPLEMENTAR CUAL VA A SER EL COSTE 
    # la idea seria tener en cuenta los transbordos y con la informacion que tenemos recolectada podemos tener en cuenta cuando pasa el tren y todo
    # Si estas ya en el tren no tienes que esperar a que pase etc etc etc

    if(actual == nuevo):
        return 0

    devolver = 0

    if(actual.id == nuevo.id):#transbordo hay que bajar y esperar al siguiente tren

        devolver = TRANSBORDOS[actual.lineas][nuevo.lineas] #tiempo añadido del transbordo
        tiempoTranscurrido = actual.g + devolver #tiempo que ha pasado desde que se ha salido de la estacion inicial

        return devolver

    #en el resto de casos ya estamos dentro del tren no hay que esperar a por el 

    #obtener cuanto se tarda en llegar a la siguiente estacion
    #Buscamos simepre cuando pasa el sigiente tren como todos los nuemros son enteros no errores de redondeo asi que si ya esats en el tren el tiempo al siguente tren es 0 
    #Como la complejidad es contante tampoco pasa mucho por hacerlo cada vez
    tiemporTranscurrido = esperarTren(actual,nuevo,actual.g) #tiempo que hay que esperar al tren en la estacion actual
    tiempoTranscurrido = GRAFO[actual][nuevo]["weight"] #tiempo que se tarda en llegar a la siguiente estacion

    return tiempoTranscurrido

def esperarTren(paradaSalida, paradaDestino, tiempoTranscurrido):
    #TODO implementar la funcion que calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 
    horaActual = getHoraActual(tiempoTranscurrido) 
    #conseguir la direccion en la que va el tren

    #para la linea 1 si el id sube es que vamos hacia exposicion y sino hacia talleres
    #para la linea 2 si crece vamos a general y sino Sendero pero como comparte el ide con uno de la linea 1 tiene el id de la linea 1 lo cambiamos momentaneamente para que este colocado
    #Ocurre precido con la linea 3 si crece es hacia hospital sino hacia General zaragoza
    #pero de esto dejamos que se encarge el grafo
    tiempoHastaAqui = GRAFO[paradaSalida][paradaDestino]["tiempoHastaAqui"]
    #Obtener en que intervalo de trenes estamos y cuando psa el siguiente tren

    if paradaSalida.lineas == 1 or paradaSalida.lineas == 2:
        devolver = esperarLinea1y2(horaActual,tiempoHastaAqui)
    else:
        devolver = esperarLinea3(horaActual,tiempoHastaAqui)

    return devolver



def esperarLinea1y2(horaActual,tiempoHastaAqui): #es igual en ambas lineas
    #implementar la funcion que calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 
    horaPorEstacion = horaActual - tiempoHastaAqui #hora que es en la estacion de salida 
    
    if horaPorEstacion >= 5*60 and horaPorEstacion < 10*60:#cada 10 min el tren
        #coger el siguiente tren 
        normalizar = horaPorEstacion - 5*60
        tiempoHastaSiguienteTren = (-normalizar % 10)

    elif horaPorEstacion >= 10*60 and horaPorEstacion < (14*60+30):#cada 15 min el tren

        #coger el siguiente tren 
        normalizar = horaPorEstacion - 10*60
        tiempoHastaSiguienteTren = (-normalizar % 15)

    elif horaPorEstacion >= (14*60+30) and horaPorEstacion < (22*60+30):#cada 10 min el tren
        #coger el siguiente tren 
        normalizar = horaPorEstacion - (14*60+30)
        tiempoHastaSiguienteTren = (-normalizar % 10)
    elif horaPorEstacion >= (22*60+30) and horaPorEstacion < (23*60+45):#cada 15 min el tren
        #coger el siguiente tren 
        normalizar = horaPorEstacion - (22*60+30)
        tiempoHastaSiguienteTren = (-normalizar % 15)

    elif horaPorEstacion >= (23*60+45) and horaPorEstacion <= (23*60+55):#cada 10 min el tren
        #coger el siguiente tren 
        normalizar = horaPorEstacion - (23*60+45)
        tiempoHastaSiguienteTren = (-normalizar % 10)

    else:#hasta las 5 de la mañana no hay trenes
        if horaPorEstacion > 23*60+55:
            tiempoHastaSiguienteTren = (24*60 - horaPorEstacion) + 5*60
        else:
            tiempoHastaSiguienteTren = 5*60 - horaPorEstacion

    return tiempoHastaSiguienteTren


def esperarLinea3(horaActual,tiempoHastaAqui):
    #implementar la funcion que calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 
    horaPorEstacion = horaActual - tiempoHastaAqui #hora que es en la estacion de salida 
    
    if horaPorEstacion >= 5*60 and horaPorEstacion < (23*60+45):#cada 15 min el tren
        #coger el siguiente tren 
        normalizar = horaPorEstacion - 5*60
        tiempoHastaSiguienteTren = (-normalizar % 15)

    elif horaPorEstacion >= (23*60+45) and horaPorEstacion <= (23*60+55):#cada 10 min el tren
        #coger el siguiente tren 
        normalizar = horaPorEstacion - (23*60+45)
        tiempoHastaSiguienteTren = (-normalizar % 10)

    else:#hasta las 5 de la mañana no hay trenes
        if horaPorEstacion > 23*60+55:
            tiempoHastaSiguienteTren = (24*60 - horaPorEstacion) + 5*60
        else:
            tiempoHastaSiguienteTren = 5*60 - horaPorEstacion

    return tiempoHastaSiguienteTren
    




def getHoraActual(tiempo):
    #sumarle a la hora de inicio el tiempo transcurrido
    
    return (TIEMPO_DE_SALIDA + tiempo)%(24*60) #devolvemos la hora en minutos del dia