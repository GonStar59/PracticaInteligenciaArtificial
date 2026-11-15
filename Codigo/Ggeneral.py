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

    #Obtener en que intervalo de trenes estamos y cuando psa el siguiente tren
    if paradaSalida.lineas == 1:
        devolver = esperarLinea1()
    elif paradaSalida.lineas == 2:
        devolver = esperarLinea2()
    else:
        devolver = esperarLinea3()

    return devolver



def esperarLinea1():
    #TODO implementar la funcion que calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 
    return 0

def esperarLinea2():
    #TODO implementar la funcion que calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 
    return 0

def esperarLinea3():
    #TODO implementar la funcion que calcula cuanto hay que esperar al tren en la estacion parada devuelve el tiempo que hay que esperara en min 
    return 0




def getHoraActual(tiempo):
    #sumarle a la hora de inicio el tiempo transcurrido
    
    return TIEMPO_DE_SALIDA + tiempo