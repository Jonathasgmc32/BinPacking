import math, os

def first_fit(caminho_arquivo, nome_arquivo):
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        linhas = [linha.strip() for linha in f.readlines()]

    qtd_pesos = int(linhas[0])
    size_caixas = int(linhas[1])
    pesos_objetos = list(map(int, linhas[2:2 + qtd_pesos]))

    valor_otimo = math.ceil(sum(pesos_objetos) / size_caixas)

    caixas = [0]
    caixas_listagem = [[]]

    for peso in pesos_objetos:
        colocado = False
        for i, carga in enumerate(caixas):
            if carga + peso <= size_caixas:
                caixas[i] += peso
                caixas_listagem[i].append(peso)
                colocado = True
                break

        if not colocado:
            caixas.append(peso)
            caixas_listagem.append([peso])

    pasta_saida = "./Resultados/first-fit"
    nome_base, _ = os.path.splitext(nome_arquivo)
    nome_saida = f"{nome_base}_resultado.txt"
    os.makedirs(pasta_saida, exist_ok=True)

    caminho_arquivo = os.path.join(pasta_saida, nome_saida)

    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        f.write(f"Número de caixas obtido: {len(caixas)}\n")
        f.write(f"Resultado esperado (ótimo): {valor_otimo}\n")
        f.write(f"Capacidade das caixas: {size_caixas}\n\n")
        f.write("Distribuição:\n")
        for i, lista in enumerate(caixas_listagem, start=1):
            f.write(f"Caixa {i}: {lista} (total = {caixas[i-1]})\n")

    return len(caixas), valor_otimo, size_caixas, caixas, caixas_listagem, caminho_arquivo

    