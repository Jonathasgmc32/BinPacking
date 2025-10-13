import math, os

def best_fit(caminho_arquivo, nome_arquivo):
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        linhas = [linha.strip() for linha in f.readlines()]

    qtd_pesos = int(linhas[0])
    size_caixas = int(linhas[1])
    pesos_objetos = list(map(int, linhas[2:2 + qtd_pesos]))

    valor_otimo = math.ceil(sum(pesos_objetos) / size_caixas)

    caixas = [0]
    caixas_listagem = [[]]

    for peso in pesos_objetos:
        melhor_caixa_index = None
        menor_sobra = size_caixas + 1

        for indice_caixa, caixa in enumerate(caixas):
            sobra_atual = size_caixas - caixa
            if peso <= sobra_atual and sobra_atual < menor_sobra:
                menor_sobra = sobra_atual
                melhor_caixa_index = indice_caixa

        if melhor_caixa_index is None:
            caixas.append(peso)
            caixas_listagem.append([peso])
        else:
            caixas[melhor_caixa_index] += peso
            caixas_listagem[melhor_caixa_index].append(peso)

    pasta_saida = "./Resultados/best-fit"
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
