def fase_um(c, A, b, sinais):
    num_vars = len(c)
    num_rest = len(A)

    tableau = []
    base = []
    artificiais = []


    for i in range(num_rest):
        linha = list(map(float, A[i]))          
        slack = [0.0] * num_rest                 
        artif = [0.0] * num_rest                 

        if sinais[i] == '<=':
            slack[i] = 1.0
            base.append(num_vars + i)
        elif sinais[i] == '>=':
            slack[i] = -1.0                      
            artif[i] = 1.0
            artificiais.append(num_vars + num_rest + i)
            base.append(num_vars + num_rest + i)
        elif sinais[i] == '=':
            artif[i] = 1.0
            artificiais.append(num_vars + num_rest + i)
            base.append(num_vars + num_rest + i)

        linha_total = linha + slack + artif + [float(b[i])]
        tableau.append(linha_total)

    num_cols = len(tableau[0])

    z = [0.0] * num_cols
    for j in artificiais:
        z[j] = 1.0
    for i, var in enumerate(base):
        if var in artificiais:
            for j in range(num_cols):
                z[j] -= tableau[i][j]

    tableau.append(z)

    print("\n=== Tabela Inicial (Fase I) ===")
    _print_tableau(tableau)

    while True:
        negativos = [(j, tableau[-1][j])
                     for j in range(num_cols - 1)
                     if tableau[-1][j] < -1e-8]
        if not negativos:
            break
        coluna_pivo = min(negativos, key=lambda x: x[1])[0]

        razoes = [(i, tableau[i][-1] / tableau[i][coluna_pivo])
                  for i in range(num_rest)
                  if tableau[i][coluna_pivo] > 1e-8]
        if not razoes:
            print("Problema ilimitado na Fase I.")
            return None, None

        linha_pivo = min(razoes, key=lambda x: x[1])[0]
        _pivotar(tableau, linha_pivo, coluna_pivo)
        base[linha_pivo] = coluna_pivo

    if abs(tableau[-1][-1]) > 1e-8:
        print(f"Problema inviável (w* = {tableau[-1][-1]:.6f} ≠ 0).")
        return None, None

    tableau = tableau[:-1]

    print("\n=== Tabela Final da Fase I ===")
    _print_tableau(tableau)

    for i, var in enumerate(base):
        if var in artificiais:
            substituiu = False
            for j in range(num_vars + num_rest):  
                if j in artificiais:
                    continue
                col = [tableau[k][j] for k in range(num_rest)]
                if abs(col[i] - 1.0) < 1e-8 and all(abs(col[k]) < 1e-8 for k in range(num_rest) if k != i):
                    if j not in base:
                        base[i] = j
                        substituiu = True
                        break
            if not substituiu:
                print(f"Aviso: variável artificial na base [{i}] não pôde ser substituída.")

    print("\nBase final da Fase I:", base)
    return base, tableau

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