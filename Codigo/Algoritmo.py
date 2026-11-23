# Base del algoritmo A* 
# Segun vayamos implementando el resto de clases habra actulizarlo un poco
import math
from Constantes import ESTACIONES, GRAFO, ACCESIBLE
from pqdict import pqdict # Cola de prioridad y diccionario (como heap pero puedes cambiar la prioridad)


# HAY QUE AÑADIR EL PARÁMETRO ACCESIBLE A TODAS LAS ESTACIONES DEL JSON

def A_estrella(inicio,meta,conseguirG):
    # Para la lista abierta se tiene que tener de manera eficiente una estructura de 
    # datos que mantenga la siguiente estacion de menor coste arriba, o sea, tiene que ser una lista ordenada por coste.
    # La idea seria usar un monticulo, que es una cola de prioridades ya que lo que necesitamos es sacar un nodo cada vez
    # y ademas tiene complejidad logaritimica en el add y delete cosa que nos viene muy bien.

    listaAbierta = pqdict()

    # Para la lista cerrada solo queremos saber si ese nodo ya lo habiamos abierto, 
    # para esto usamos un hashset, que nos da complejidad constante por lo que es perfecto
    listaCerrada = set() # colección sin orden y sin elementos repetidos

    
    # Como en las metas, puede haber posibles salidas distintas desde la misma estacion
    posiblesSalidas = ESTACIONES[inicio.id].values() # Estaciones a las que podemos ir desde la estación inicial 
    for salida in posiblesSalidas:
        # Calcularemos la h del nodo inicial y la g que es cuanto hay que esperar al siguiente tren y añadimos su suma al coste (f) del nodo inicial
        salida.setG(conseguirG(salida, salida))  # Calculamos el coste g del nodo inicial
        salida.nuevoCoste(salida.getH(meta) + salida.g)
        #limpiar por ejecuciones anteriores
        salida.setAnterior(None)
        salida.costeFalso=0
        # Añadimos el nodo inicial a la lista abierta
        listaAbierta.additem(salida, salida.coste)
  
    # Iteramos hasta que hallamos llegado a la meta y como se tratará de un grafo conexo siempre se llega a la meta pero podemos intentar considerar este caso special de que sea imposible
    # La salida se gestiona dentro del bucle ya que al haber varias metas hay que devolver a la meta que se ha llegado antes (son la misma meta pero en distintas lineas, en la vida real son la misma, en la implementacion no)
    while (listaAbierta): # En python esto es lo mismo que hacer len(listaAbierta) > 0, porque una lista vacía se evalua como False
        # Sacamos el primero nodo de la lista abierta (el nodo en la cima, aquel con menor coste)
        actual = listaAbierta.pop(default=None) #nunca estam mal ser precavidos

        # Añadimos el nodo a la lista cerrada, pues lo damos por visitado
        listaCerrada.add(actual)

        #Comprobamos la condicion de salida
        if actual.id == meta.id:
            return actual

        
        # Obtenemos los vecinos de la estacion actual e iteramos 
        for nuevo in GRAFO.neighbors(actual):
            # Si ya esta en la lista cerrada no lo exploramos, si es nuevo (no lo hemos explorado), calculamos su coste 
            if nuevo in listaCerrada:
                continue
            #limpiar coste falso de jecuciones anteriores solo puede haberlo si en nodo nuevo ya esta en la lista abierta vemos si esta y si no esta lo ponemos como 0

            if nuevo not in listaAbierta:
                nuevo.costeFalso = 0
            
            costeFalsoViejo = nuevo.costeFalso #Guardamos la penalizacion anterior por si la necesitamos restaurar después en caso de que el nuevo coste sea peor
            nuevoG = conseguirG(actual, nuevo) + actual.g + actual.costeFalso #Suma del coste nuevo con su penalización(si la hay) más la g actual más la penalización anterior(si existe)
            coste = nuevoG + nuevo.getH(meta) #Coste + la h

            if math.isinf(coste): 
                continue
            
            value = listaAbierta.getitem(nuevo, default=None)
            if value is None or coste < value: #Si el nodo es nuevo o tiene menos coste actualizamos el valor de la g y el coste en la lista, etc
                listaAbierta[nuevo]=coste
                nuevo.setG(nuevoG-nuevo.costeFalso) #Restamos el coste falso, es decir, las penalizaciones acumuladas para obtener el tiempo real y lo guardamos en la g
                nuevo.nuevoCoste(coste)
                nuevo.setAnterior(actual)
                
            else: #Como el coste nuevo es mayor que el anterior recuperamos la penalizacion anterior y lo dejamos como estaba porque tenía mejor coste
                nuevo.costeFalso = costeFalsoViejo

    return None # En caso de que no haya solución, cuando llamemos a A*, debemos comprobar si lo que returnea es None, para decirle al usuario que no hay ruta
    #fin de A*
        
        
