import networkx as nx

#lo optimo seria pasar las informacion del json que tenmos a este codigo para que el resto de clase puedan imprortar comodamente las contantes 

#Por ahora lo rellenamos y si se queda relleno pues tal cual
INFO_JSON = "Informacion/info.json"

ESTACIONES = {}

ACCESIBLE = False #Hay que indicar que lo tiene que escoger el usuario 

#usamos la libreria networkX
GRAFO = nx.DiGraph()

TIEMPO_DE_SALIDA = 0 # minutos

VELOCIDAD_MAXIMA = 70 #km/h

def setVelMax(nueva):
    VELOCIDAD_MAXIMA = nueva

def setTSalida(nuevo):
    TIEMPO_DE_SALIDA = nuevo