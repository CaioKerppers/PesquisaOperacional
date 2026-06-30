import os
from simplex import executar_simplex
from branch_bound import branch_and_bound


def _separador(char='=', n=55):
    print(char * n)


def _resumo_simplex(arq):
    _separador()
    print(f"  [SIMPLEX]  {arq}")
    _separador()
    resultado = executar_simplex(arq, retornar_resultado=True)
    _separador('-')
    if resultado[0] is None:
        print("  Problema inviável ou ilimitado.")
    else:
        tipo, solucao, valor_obj = resultado
        print("  Resumo Final (Simplex):")
        for i, val in enumerate(solucao):
            print(f"    x{i+1} = {round(val, 6)}")
        print(f"  Valor ótimo ({tipo}): {round(valor_obj, 6)}")
    _separador()


def _resumo_bb(arq):
    _separador()
    print(f"  [BRANCH AND BOUND]  {arq}")
    _separador()
    resultado = branch_and_bound(arq, verbose=True)
    _separador('-')
    if resultado[0] is None:
        print("  Problema inviável ou sem solução inteira.")
    else:
        tipo, solucao, valor_obj = resultado
        print("  Resumo Final (Branch and Bound):")
        for i, val in enumerate(solucao):
            print(f"    x{i+1} = {round(val, 6)}")
        print(f"  Valor ótimo ({tipo}): {round(valor_obj, 6)}")
    _separador()


def _escolher_metodo():
    print("\n" + "=" * 55)
    print("  Escolha o método de resolução:")
    print("    1 - Simplex (relaxação contínua)")
    print("    2 - Branch and Bound (solução inteira)")
    print("    3 - Ambos")
    print("=" * 55)
    while True:
        opcao = input("  Opção [1/2/3]: ").strip()
        if opcao in ('1', '2', '3'):
            return opcao
        print("  Entrada inválida. Digite 1, 2 ou 3.")


def main():
    arquivos = sorted([f for f in os.listdir('.')
                       if f.startswith('input') and f.endswith('.txt')])

    if not arquivos:
        print("Nenhum arquivo input*.txt encontrado no diretório atual.")
        return

    print(f"\nArquivos encontrados: {arquivos}")
    opcao = _escolher_metodo()

    for arq in arquivos:
        print(f"\n\n{'#'*55}")
        print(f"  Arquivo: {arq}")
        print(f"{'#'*55}")

        if opcao == '1':
            _resumo_simplex(arq)

        elif opcao == '2':
            _resumo_bb(arq)

        else:  # ambos
            _resumo_simplex(arq)
            print()
            _resumo_bb(arq)


if __name__ == "__main__":
    main()