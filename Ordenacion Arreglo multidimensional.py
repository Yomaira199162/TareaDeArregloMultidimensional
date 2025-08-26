# Programa: Ordenar fila específica con Bubble Sort

# Matriz 3x3
matriz = [
    [34, 12, 25],
    [9, 50, 18],
    [42, 7, 30]
]

def bubble_sort(lista):
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

def ordenar_fila(matriz, fila):
    if 0 <= fila < len(matriz):
        bubble_sort(matriz[fila])
    else:
        print("Fila inválida")

# Mostrar matriz original
print("Matriz original:")
for fila in matriz:
    print(fila)

# Ordenar la fila 1 (segunda fila)
ordenar_fila(matriz, 1)

# Mostrar matriz modificada
print("\nMatriz con la fila 1 ordenada (Bubble Sort):")
for fila in matriz:
    print(fila)