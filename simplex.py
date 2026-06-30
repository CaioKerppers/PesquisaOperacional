from parser import ler_problema
from fase1 import fase_um
from fase2 import fase_dois


def executar_simplex(arquivo, retornar_resultado=False):
    tipo, c, A, b, sinais = ler_problema(arquivo)

    print(f"\n{'='*50}")
    print(f"Arquivo : {arquivo}")
    print(f"Tipo    : {tipo}")
    print(f"c       : {c}")
    print("A:")
    for linha in A:
        print("  ", linha)
    print(f"b       : {b}")
    print(f"sinais  : {sinais}")

    c_interno = [-x for x in c] if tipo == 'Max' else list(c)
    precisa_fase1 = any(s in ('>=', '=') for s in sinais)

    if not precisa_fase1:
        print("\n--- Sem necessidade de Fase I (todas restrições <=) ---")
        num_rest = len(A)
        tableau_base = []
        for i in range(num_rest):
            linha = list(map(float, A[i]))
            slack = [0.0] * num_rest
            slack[i] = 1.0
            tableau_base.append(linha + slack + [float(b[i])])

        base_inicial = [len(c) + i for i in range(num_rest)]
        print("Base inicial (folgas):", base_inicial)

        print("\n--- INICIANDO FASE II ---")
        solucao, valor_obj = fase_dois(c_interno, tableau_base, base_inicial)
    else:
        print("\n--- INICIANDO FASE I ---")
        base_viavel, tableau = fase_um(c_interno, A, b, sinais)
        if base_viavel is None:
            print("Problema inviável na Fase I.")
            if retornar_resultado:
                return None, None, None
            return

        print("\n--- INICIANDO FASE II ---")
        solucao, valor_obj = fase_dois(c_interno, tableau, base_viavel)
    if solucao is None:
        print("Problema ilimitado.")
        if retornar_resultado:
            return None, None, None
        return
    if tipo == 'Max':
        valor_obj = -valor_obj

    print("\n=== Solução Ótima ===")
    for i, val in enumerate(solucao):
        print(f"  x{i+1} = {round(val, 6)}")
    print(f"  Valor ótimo: {round(valor_obj, 6)}")

    if retornar_resultado:
        return tipo, solucao, valor_obj