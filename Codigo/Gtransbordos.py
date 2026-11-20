from Ggeneral import conseguirG

def gTransbordosPenalizados(actual,nuevo):
    penalizacion = 0
    #Penalizar los transbordos

    if(actual.id == nuevo.id and actual != nuevo): #Comprobamos si es transbordo
    
            penalizacion = 10 #Podemos hacerlo más grande si es necesario, depende de lo mucho que queramos que se eviten los transbordos en esta g
            
    nuevo.costeFalso = penalizacion + actual.costeFalso #Guardamos en el coste falso de nuevo la suma de su penalización más el coste falso que acumula actual

    return penalizacion + conseguirG(actual,nuevo) #Devolvemos la g general + la penalización (0 si no es transbordo y 10 si lo es)

