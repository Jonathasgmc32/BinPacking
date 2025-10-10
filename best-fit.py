import os, math

pasta = "./Randomly_Generated"

for nome_arquivo in os.listdir(pasta):
    if nome_arquivo.endswith(".txt"):
        caminho_completo = os.path.join(pasta, nome_arquivo)
        with open(caminho_completo, "r", encoding="utf-8") as f:
            linhas = [linha.strip() for linha in f.readlines()]
    qtd_pesos = linhas[0]
    size_caixas = linhas[1]
    pesos_objetos = linhas[2:2 + qtd_pesos]
    valor_otimo = math.ceil(pesos_objetos.sum()/qtd_pesos)
    caixas = [0]
    for indice_pesos, peso in enumerate(pesos_objetos):
        melhor_caixa_index = "null"
        menor_sobra = size_caixas + 1
        for indice_caixa, caixa in enumerate(caixas):
            sobra_atual = size_caixas - caixa

            if peso <= sobra_atual & sobra_atual < menor_sobra:
                menor_sobra = sobra_atual
                melhor_caixa_index = indice_caixa
        if melhor_caixa_index == "null":
            caixas.append(peso)
        else:
            caixas[melhor_caixa_index] = caixas[melhor_caixa_index] + peso

    pasta_saida = "./Resultados/best-fit"
    nome_base, _ = os.path.splitext(nome_arquivo)
    nome_saida = f"{nome_base}_resultado.txt"
    os.makedirs(pasta_saida, exist_ok=True)

    caminho_arquivo = os.path.join(pasta_saida, nome_saida)

    x = len(caixas)
    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        f.write(f"Resultado obtido para o número mínimo de caixas: {x}\n")
        f.write(f"Resultado esperado para o número mínimo de caixas: {valor_otimo}\n")