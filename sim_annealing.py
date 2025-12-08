import random, math, os

def gerar_vizinho(solucao_atual, capacidade):
    vizinho = [list(b) for b in solucao_atual] 
    bin_escolhida_idx = random.randrange(len(vizinho))
    bin_escolhida = vizinho[bin_escolhida_idx]
    vizinho.pop(bin_escolhida_idx)
    size_for = len(bin_escolhida)
    idx_afetadas = []
    idx_afetadas_orig = []

    for i in range(size_for):
        candidatas_add = []
        for j, box in enumerate(vizinho):
            if (capacidade - sum(box)) >= bin_escolhida[i]:
                candidatas_add.append(j)
        if len(candidatas_add) > 0:
            idx_add = candidatas_add[random.randrange(len(candidatas_add))]
            vizinho[idx_add].append(bin_escolhida[i])
            bin_escolhida[i] = 0
            idx_afetadas.append(idx_add)
    restantes = [item for item in bin_escolhida if item != 0]
    if len(restantes) > 0:
        for i in range(len(idx_afetadas)):
            if idx_afetadas[i] >= bin_escolhida_idx:
                idx_afetadas[i] = idx_afetadas[i] + 1
        vizinho.insert(bin_escolhida_idx, restantes)
        idx_afetadas.append(bin_escolhida_idx)
        idx_afetadas_orig = idx_afetadas
    else:
        for i in range(len(idx_afetadas)):
            if idx_afetadas[i] >= bin_escolhida_idx:
                idx_afetadas_orig.append(idx_afetadas[i] + 1)
    return vizinho, idx_afetadas, idx_afetadas_orig

def calcular_custo(bins, capacidade, qtd_caixas_heuris, afetados):
    max_caixas = qtd_caixas_heuris
    pesoQC = 0.7
    pesoDesp = 0.3
    num_bins = len(bins)
    capacMax = capacidade * num_bins

    
    desperdicio_total = 0
    
    desps = []
    for i, bin in enumerate(bins):
        if i in afetados:
            espaco_utilizado = sum(bin)
            desperdicio = capacidade - espaco_utilizado
            desps.append(desperdicio)
    if len(desps) == 0:
        melhor = 0
    else:
        melhor = min(desps)    
    custo_tamanho = pesoQC * (num_bins/max_caixas)
    custo_desperdicio = pesoDesp * (melhor/capacidade)
    return custo_tamanho + custo_desperdicio

def simulated_annealing(result_heuris, caminho_arquivo, nome_arquivo, T_inicial=10000, T_final=1, fator_resfriamento=0.999):
    
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        linhas = [linha.strip() for linha in f.readlines()]

    qtd_pesos = int(linhas[0])
    size_caixas = int(linhas[1])
    pesos_objetos = list(map(int, linhas[2:2 + qtd_pesos]))

    valor_otimo = math.ceil(sum(pesos_objetos) / size_caixas)
    qtd_caixas_heuris = len(result_heuris)

    solucao_atual = result_heuris
    
    melhor_solucao = solucao_atual
    melhor_custo = calcular_custo(melhor_solucao, size_caixas, qtd_caixas_heuris, list(range(len(melhor_solucao))))
    
    T = T_inicial

    while T > T_final:
        vizinho, idx_afetados, idx_afetados_orig = gerar_vizinho(solucao_atual, size_caixas)
        custo_vizinho = calcular_custo(vizinho, size_caixas, qtd_caixas_heuris, idx_afetados)
        custo_atual = calcular_custo(solucao_atual, size_caixas, qtd_caixas_heuris, idx_afetados_orig)
        
        delta_custo = custo_vizinho - custo_atual
        
        if delta_custo < 0:
            solucao_atual = vizinho
            custo_atual = custo_vizinho
            
            if custo_atual < melhor_custo:
                melhor_custo = custo_atual
                melhor_solucao = [list(b) for b in vizinho]
                
        else:
            probabilidade = math.exp(-delta_custo / T)
            
            if random.random() < probabilidade:
                solucao_atual = vizinho
                custo_atual = custo_vizinho
                
        T *= fator_resfriamento

    
    pasta_saida = "./Resultados/simulated-annealing"
    nome_base, _ = os.path.splitext(nome_arquivo)
    nome_saida = f"{nome_base}_resultado.txt"
    os.makedirs(pasta_saida, exist_ok=True)

    caminho_arquivo = os.path.join(pasta_saida, nome_saida)

    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        f.write(f"Número de caixas obtido: {len(melhor_solucao)}\n")
        f.write(f"Resultado esperado (ótimo): {valor_otimo}\n")
        f.write(f"Capacidade das caixas: {size_caixas}\n\n")
        f.write("Distribuição:\n")
        for i, lista in enumerate(melhor_solucao, start=1):
            f.write(f"Caixa {i}: {lista} (total = {sum(lista)})\n")
        
    return caminho_arquivo, len(melhor_solucao), valor_otimo, size_caixas