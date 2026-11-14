# Base del algoritmo A* 
# Segun vayamos implementando el resto de clases habra actulizarlo un poco
from Codigo.Constates import ESTACIONES
from pqdict import pqdict


def A_estrella(inicio, meta, grafo):
    # Para la lista abierta se tiene que tener de manera eficiente una estructura de 
    # datos que mantenga la siguiente estacion de menor coste arriba, osea tiene que ser una lista ordenada por coste.
    # La idea seria usar un monticulo, que es una cola de prioridades ya que lo que necesitamos es sacar un nodo cada vez
    # y ademas tiene complejidad logaritimica en el add y delete cosa que nos viene muy bien.

    listaAbierta = pqdict()

    # Para la lista cerrada solo queremos saber si ese nodo ya lo habiamos abierto, 
    # para esto usamos un hashset, que nos da complejidad constante por lo que es perfecto
    listaCerrada = set()

    #como en las metas puede haber posibles salidas distintas desde la misma estacion.
    posiblesSalidas = ESTACIONES[inicio.id]
    for salida in posiblesSalidas:
        # Calcularemos la h del nodo inicial y la g que es 0 (obvio) y añadimos su suma al coste (f) del nodo inicial
        salida.setG(0)
        salida.coste = salida.getH(meta) + salida.g
        
        # Añadimos el nodo inicial a la lista abierta
        listaAbierta.additem(salida, salida.coste)
  
    #Iteramos hasta que hallamos llegado a la meta y como se tratará de un grafo conexo siempre se llega a la meta pero podemos intentar considerar este caso special de que sea imposible
    #La salida se gestiona dentro del bucle ya que al haber varias metas hay que devolver a la meta que se ha llegado antes. En el fondo son la misma meta pero en distintas lineas pero en la vida real son la misma en la implementacion no
    while (len(listaAbierta) > 0):
        # Sacamos en primero nodo de la lista abierta (el nodo en la cima)
        actual = listaAbierta.pop(default=None)#para que no lanze excepciones si la lista esta vacia y no hay nodo que sacar

        # Obtenemos los vecinos de la estacion actual e iteramos 
        for nuevo in grafo[actual]:
           # Si ya esta en la lista cerrada no lo exploramos
            if nuevo in listaCerrada:
                continue

            #calculamos el nuevo coste 
            coste = conseguirG(actual, nuevo) + actual.g + nuevo.getH(meta)

            
            #TODO
            #en este caso es un nodo nuevo que habra que añadir a la lista abierta lo añadimos entonces 
            #pueden ocurrir varias cosas este nodo ya tiene un costecalculado si el nuevo coste es mayor se ignora el nuevo si es menor se actualiza el coste su g y su anterior y hay que eliminar el anterior de la lista abierta y añadir el nuevo
            #Python es una mierda y no tiene su heap la funcion de change key asi que nos buscamos la vida o buscamos otra libreria con un heap de verdad y no la mierda de libreria esatndar de python 
            #esat funcionalidad creo recordad que se programo en AED pero como dudo que podamos modificar la libreria de python para añadir a buscarse la vida
            #Me parece qfatal que en vez de programarla su opcion dada por la libreria official sea dejar la basusra ahi y marcarla como obsoleta 
            value = listaAbierta.getitem(nuevo, default=None)
            if value is not None:#nodo antiguo
                if coste < value:
                    #actulizamos el nuevo coste camino en el nodo y en el  heap
                    listaAbierta.updateitem(nuevo, coste)
                    nuevo.nuevoCoste(coste)
                    nuevo.setAnterior(actual)
                #como el coste nuevo es mayor que el anterior se ignora este camino

            else:#nodo nuevo
                #añadimos el nodo nuevo a la lista y actulizamos la infomcion del nodo
                listaAbierta.additem(nuevo, coste)
                nuevo.nuevoCoste(coste)
                nuevo.setAnterior(actual)

            #este es todo el algoritmo en el fondo asi que fin .
        


        #buscar las posibles metas puede haber varias si la ultima estacion tiene transbordo y se puede llegar a la meta por varias lineas de metro distintas
        posiblesMetas = ESTACIONES[meta.id]
        for metas in posiblesMetas:
            if metas in listaCerrada:
                return metas


def conseguirG(actual, nuevo):

    # TODO IMPLEMENTAR CUAL VA A SER EL COSTE 
    # la idea seria tener en cuenta los transbordos y con la informacion que tenemos recolectada podemos tener en cuenta cuando pasa el tren y todo
    # Si estas ya en el tren no tienes que esperar a que pase etc etc etc
    return 0