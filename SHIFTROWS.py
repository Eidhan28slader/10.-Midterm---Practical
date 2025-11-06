def dimension(matriz):
    filas = len(matriz)
    if filas > 0:
        columnas = len(matriz[0])
    else:
        columnas = 0
    return filas, columnas

def imprimir(A):
    f, c = dimension(A)
    for i in range(0, f):
        print("| ", end="")
        for j in range(0, c):
            print("{:>5} |".format(A[i][j]), end="")
        print("")


def shift_rows(state):
    f, c = dimension(state)
    resultado = [] 
    for i in range(f):
        fila = state[i]
        nueva_fila = fila[i:] + fila[:i]   
        resultado.append(nueva_fila)

    return resultado

state = [
    ["S0,0", "S0,1", "S0,2", "S0,3"],
    ["S1,0", "S1,1", "S1,2", "S1,3"],
    ["S2,0", "S2,1", "S2,2", "S2,3"],
    ["S3,0", "S3,1", "S3,2", "S3,3"]
]

print("\n MATRIZ ORIGINAL:")
imprimir(state)

state_shifted = shift_rows(state)

print("\n MATRIZ DESPUÉS DE SHIFT ROWS:")
imprimir(state_shifted)
