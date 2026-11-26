import math
import Constantes
from Ggeneral import conseguirG

def gAccesible(actual,nuevo):
    #Obtenemos un coeficiente de ponderacion como las velocidades de una silla de reuda oscilan los 0.5-0.8 m/s y las de personas Adultas son alrededor de 1.43m/s 
    # El coeficiente estara entre 1.43/0.8= 1,78 y 1,43/0.5 = 2,86 como ya hemos estimado para arriba el tiempo de cambio de estaciones nos quedaremos con un coeficiente de 3 veces mas en silla que andando
    #Ya que debido ha ir en silla habra cosas que sean mas tediosas como los salva escaleras y demas
    # Por lo que le volveremos a sumar el tiempo de transbordo ya que en la generel se le suma una vez
    coef=1  #coef base  
    if(actual == nuevo):
        return 0
    #por si en algun momento queremos modificar el coeficiente hay un cambio en es sistema o algo
    if(actual.id == nuevo.id and actual != nuevo and (actual.accesible and nuevo.accesible) ): #Comprobamos si es transbordo y en cuyo caso añadimos el nuevo coste por ir en silla de ruedas
        coef = 3
    elif actual.id == nuevo.id and actual != nuevo : #transbordo no accesible
        coef = math.inf   

    extraSilla = (coef-1)*Constantes.GRAFO[actual][nuevo]['weight']

    if math.isnan(extraSilla): extraSilla=0

    return extraSilla + conseguirG(actual,nuevo) #Devolvemos la g general mas el añadido por ir en silla de rueda

