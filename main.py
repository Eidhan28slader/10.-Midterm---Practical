
MATRIZ_INCREMENTO = [
    [2, 3, 1, 1],
    [1, 2, 3, 1],
    [3, 1, 2, 3],
    [1, 1, 2, 1]
]

def text_to_ascii_matrix(texto):
    convertidor_ascii = [ord(char) for char in texto]
    
    matrix = [[0] * 4 for _ in range(4)]
    
    row = 0
    col = 0
    
    for code in convertidor_ascii:
        if row < 4:
            matrix[row][col] = code
            col += 1
            if col == 4:
                col = 0
                row += 1
    
    return matrix

def print_matrix(matrix, titulo=""):
    if titulo:
        print(f"\n{titulo}:")
    for row in matrix:
        print(row)

def sumar_matrices(matriz1, matriz2):
    resultado = [[0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            resultado[i][j] = matriz1[i][j] + matriz2[i][j]
    return resultado

ingreso = input("Ingrese la oracion que desea procesar: ")

matriz_ascii = text_to_ascii_matrix(ingreso)

print_matrix(matriz_ascii, "Matriz de códigos ASCII del texto")
print_matrix(MATRIZ_INCREMENTO, "Matriz de incremento")

matriz_resultado = sumar_matrices(matriz_ascii, MATRIZ_INCREMENTO)
print_matrix(matriz_resultado, "Matriz resultado de la suma")
