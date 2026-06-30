def multiplicar_matrizes(A, B):
    resultado = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                resultado[i][j] += A[i][k] * B[k][j]
    return resultado

def determinante(m):
    if len(m) == 1:
        return m[0][0]
    if len(m) == 2:
        return m[0][0]*m[1][1] - m[0][1]*m[1][0]
    det = 0
    for c in range(len(m)):
        minor = [linha[:c] + linha[c+1:] for linha in m[1:]]
        det += ((-1) ** c) * m[0][c] * determinante(minor)
    return det

def inversa(m):
    n = len(m)
    det = determinante(m)
    if det == 0:
        raise ValueError("Matriz singular.")
    cofatores = []
    for r in range(n):
        linha = []
        for c in range(n):
            menor = [m[i][:c] + m[i][c+1:] for i in range(n) if i != r]
            cof = ((-1) ** (r + c)) * determinante(menor)
            linha.append(cof)
        cofatores.append(linha)
    cof_transposta = list(map(list, zip(*cofatores)))
    return [[cof_transposta[i][j] / det for j in range(n)] for i in range(n)]

def print_tableau(tableau):
    for linha in tableau:
        print([round(v, 4) for v in linha])