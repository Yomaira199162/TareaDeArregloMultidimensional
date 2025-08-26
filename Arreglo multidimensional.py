# Programa: Búsqueda en arreglo multidimensional

# Definimos la matriz 3x3

matriz = [
    [30, 40, 50],
    [240, 100, 80],
    [60, 90, 20]
]

# Probamos si se puede imprimir

print (matriz)

def buscar_valor(matriz, valor):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == valor:
                return (i,j)
    return None

valorBuscar= 240
posicion=buscar_valor(matriz,valorBuscar)

if posicion: print(f"el valor {valorBuscar} se encontro en la posicion: fila{posicion[0]},columna{posicion[1]}")
else: print(f"el valor{valorBuscar} no se encontro en la matriz")

