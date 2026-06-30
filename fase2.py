def fase_dois(c_original, tableau_fase1, base_fase1):
    print("\nc_original recebido na Fase II:", c_original)

    num_vars = len(c_original)
    num_rest = len(tableau_fase1)
    num_cols_fase1 = len(tableau_fase1[0])

    colunas_validas = list(range(num_vars + num_rest))   
    colunas_validas.append(num_cols_fase1 - 1)            

    tableau = [[linha[j] for j in colunas_validas] for linha in tableau_fase1]
    num_colunas = len(tableau[0])  

    base = [var if (var is not None and var < num_vars + num_rest) else None
            for var in base_fase1]

    print("Base usada na Fase II:", base)

    z = [0.0] * num_colunas

    for j in range(num_vars):
        z[j] = float(c_original[j])
    for i, var in enumerate(base):
        if var is not None and var < num_vars:
            cb = float(c_original[var])
            if cb == 0.0:
                continue
            for j in range(num_colunas):
                z[j] -= cb * tableau[i][j]

    print("Linha Z reconstruída:", [round(x, 4) for x in z])

    tableau.append(z)

    print("\n=== Tabela Inicial (Fase II) ===")
    _print_tableau(tableau)

    while True:
        negativos = [(j, tableau[-1][j])
                     for j in range(num_vars + num_rest)
                     if tableau[-1][j] < -1e-8]
        if not negativos:
            break   

        coluna_pivo = min(negativos, key=lambda x: x[1])[0]

        razoes = [(i, tableau[i][-1] / tableau[i][coluna_pivo])
                  for i in range(num_rest)
                  if tableau[i][coluna_pivo] > 1e-8]
        if not razoes:
            print("Problema ilimitado (solução ótima → -∞).")
            return None, None

        linha_pivo = min(razoes, key=lambda x: x[1])[0]
        _pivotar(tableau, linha_pivo, coluna_pivo)
        base[linha_pivo] = coluna_pivo

    solucao = [0.0] * num_vars
    for i, var in enumerate(base):
        if var is not None and var < num_vars:
            solucao[var] = tableau[i][-1]
    valor_obj = -tableau[-1][-1]

    return solucao, valor_obj

def _pivotar(tableau, linha_pivo, coluna_pivo):
    pivo = tableau[linha_pivo][coluna_pivo]
    tableau[linha_pivo] = [v / pivo for v in tableau[linha_pivo]]
    for i in range(len(tableau)):
        if i != linha_pivo:
            fator = tableau[i][coluna_pivo]
            tableau[i] = [a - fator * b
                          for a, b in zip(tableau[i], tableau[linha_pivo])]


def _print_tableau(tableau):
    for linha in tableau:
        print([round(x, 4) for x in linha])