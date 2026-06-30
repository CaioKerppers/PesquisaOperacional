import re

def ler_problema(nome_arquivo):
    with open(nome_arquivo, 'r') as f:
        linhas = [linha.strip() for linha in f if linha.strip()]
        linhas = [l for l in linhas if not re.match(r'^x[\d,\s]+>=\s*0$', l)]

    if not linhas:
        raise ValueError(f"O arquivo '{nome_arquivo}' está vazio ou mal formatado.")

    tipo = 'Min' if 'min' in linhas[0].lower() else 'Max'
    objetivo = linhas[0].split('=', 1)[1].strip()
    c = interpretar_expressao(objetivo)

    A, b, sinais = [], [], []
    for linha in linhas[1:]:
        if '<=' in linha:
            lhs, rhs = linha.split('<=', 1)
            sinais.append('<=')
        elif '>=' in linha:
            lhs, rhs = linha.split('>=', 1)
            sinais.append('>=')
        elif '=' in linha:
            lhs, rhs = linha.split('=', 1)
            sinais.append('=')
        else:
            continue

        coef = interpretar_expressao(lhs.strip(), len(c))
        while len(coef) < len(c):
            coef.append(0.0)
        A.append(coef)
        b.append(float(rhs.strip()))

    return tipo, c, A, b, sinais


def interpretar_expressao(expr, num_vars=None):
    termos = re.findall(r'([+-]?\s*\d*\.?\d*)\s*\*?\s*x(\d+)', expr)
    if not termos:
        return []
    max_index = max(int(v[1]) for v in termos)
    n = max(num_vars or 0, max_index)
    coef = [0.0] * n
    for valor, var in termos:
        valor = valor.replace(' ', '')
        if valor in ('', '+'):
            coef_val = 1.0
        elif valor == '-':
            coef_val = -1.0
        else:
            coef_val = float(valor)
        coef[int(var) - 1] = coef_val
    return coef