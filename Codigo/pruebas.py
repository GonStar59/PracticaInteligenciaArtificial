

import math


print(math.inf)
print(math.inf*0)

print((2-4)%24)

for i in range(60):
     #coger el siguiente tren 
    normalizar = i
    normalizar = normalizar*2
    tiempoHastaSiguienteTren = (-normalizar % 15 ) //2
    print("num:",i ,"-", tiempoHastaSiguienteTren)
    