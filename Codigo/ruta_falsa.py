#Funcion falsa para hacer la interfaz sin depeder del algoritmo en las pruebas

def calcular_ruta(origen_id , destino_id, opciones):
    #ignoramos todo y devolvemos siempre la misma ruta

    if destino_id == 38:
        return None
    
    camino= [
        {"id": 9, "linea": 1},
        {"id": 10, "linea": 1},
        {"id": 11, "linea": 1},
        {"id": 12, "linea": 1},
        {"id": 12, "linea": 2},
        {"id": 28, "linea": 2},
    ]

    avisos = []

    if destino_id == 1:
        avisos.append("Aviso: La estación de destino no es accesible")

    return {
        "camino": camino,
        "coste": 15.0,  
        "transbordos": 1,
        "avisos": avisos
    }


if __name__ == "__main__":
    print(calcular_ruta(1, 28, []))
    print(calcular_ruta(1, 38, []))
    print(calcular_ruta(5, 1, []))