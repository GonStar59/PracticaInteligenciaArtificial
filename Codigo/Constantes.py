from datetime import date

import networkx as nx

#lo optimo seria pasar las informacion del json que tenmos a este codigo para que el resto de clase puedan imprortar comodamente las contantes 

#Por ahora lo rellenamos y si se queda relleno pues tal cual
INFO_JSON = "Informacion/info.json"
#si quieresi el primero cambiar el svg a png
ICON ="Informacion/Metrorrey_logo_2007_relanzado_oficialmente.svg"

ESTACIONES = {}

ACCESIBLE = False #Hay que indicar que lo tiene que escoger el usuario 

#usamos la libreria networkX
GRAFO = nx.DiGraph()

DIA_SALIDA = date.min
TIEMPO_DE_SALIDA = 0 # minutos

VELOCIDAD_MAXIMA = 70 #km/h

colores_lineas = {
    1: "#FFD60A",  # Amarillo
    2: "#00FF00",  # Verde
    3: "#FF0000",  # Rojo  
}

def setDSalida(nuevo):
    global DIA_SALIDA
    DIA_SALIDA = nuevo

def setVelMax(nueva):
    global VELOCIDAD_MAXIMA #Hacemos referencia a que estamos modificando la variable global y no solo dentro de la función
    VELOCIDAD_MAXIMA = nueva

def setTSalida(nuevo):
    global TIEMPO_DE_SALIDA #Hacemos referencia a que estamos modificando la variable global y no solo dentro de la función
    TIEMPO_DE_SALIDA = nuevo