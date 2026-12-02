
from Main import setConstantes
import Constantes
opciones = {}
tiempo_andandoFinal = 0
origen = 0
destino = 0



for i in range(0,361):

     #print(f"({i*2} % 15)//2 = {(-i*2 % 15)//2}\t {((((i+8)*2)) % 15)//2} ")
     print(f"({i} % 5) = {(-i % 5)}\t {(i% 5)} ")

setConstantes()

fallos = []
total_aristas = 0

for u, v, datos_arista in Constantes.GRAFO.edges(data=True):
     total_aristas += 1

     
     g = datos_arista["weight"]
     h = u.getH(v)


     if g < h:
          fallos.append((u, v, g, h))

print(f"Aristas comprobadas: {total_aristas}")
if not fallos:
     print("OK: En todas las aristas se cumple g >= h.")
else:
     print(f"FALLOS ENCONTRADOS: {len(fallos)}\n")
     for u, v, g, h in fallos:
          tipo = "Transbordo" if u.id == v.id else f"L{u.linea}"
          print(
               f"[{tipo}] {u.nombre} (L{u.linea}) -> {v.nombre} (L{v.linea}) | "
               f"g = {g:.4f} < h = {h:.4f} (dif = {h - g:.4f})"
          )






