import Constantes
import geopy.distance 

class Estacion:
    def __init__(self, nombre, lineas, id, latitud, longitud,accesible):
        self.id = id
        self.nombre = nombre
        self.latitud = latitud
        self.longitud = longitud
        self.linea = lineas
        self.coste = float('inf')  # Inicializamos el coste como infinito
        self.anterior = None  # Inicializamos la estación anterior como None
        self.accesible = accesible 
        self.g = 0
        self.costeFalso = 0


    def __str__(self):
        return f"(L{self.linea}) {self.nombre} "

    # El coste sera el coste estimado que se tiene hasta el final 
    def nuevoCoste(self, coste):
        self.coste = coste

    # El anteriror será la esatcion anterior de la que se viene
    def setAnterior(self, anterior):
        self.anterior = anterior

    # Definimos comparacion de estaciones, es necesario para las librerias como heap
    def __lt__(self, other): # Si podemos comparar por coste, comparamos por coste. Si no por id y si no, por linea
        if self.coste == other.coste: 
            if(self.id == other.id):
                return self.linea < other.linea
            return self.id < other.id

        return self.coste < other.coste

    # Comparamas la igualdad para que no se base en el coste por si el coste cambia 
    def __eq__(self, other):
        if not isinstance(other,Estacion):
            return False

        if(self.id == other.id):
            return self.linea==other.linea
        return False

    def __hash__(self):

        return hash((self.id,self.linea))

    def setG(self, g): # Suma de las distancias (aristas) del grafo entre la velocidad máxima
        self.g = g

    def getH(self, meta): # Heurística
        # Calculamos la distancia entre la estacion actual y la estacion final 
        distacia = geopy.distance.geodesic((self.latitud,self.longitud),(meta.latitud,meta.longitud)).km

        # Como nustra estimacion queremos que se base en el tiempo que se tarda y h tiene que ser siempre menor que el h real dividimos por la velocidad maxima
        return distacia *60 / Constantes.VELOCIDAD_MAXIMA

