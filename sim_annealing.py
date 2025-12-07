import random, math, os

def gerar_vizinho(solucao_atual, capacidade):
    vizinho = [list(b) for b in solucao_atual] 

    bin_origem_idx = random.randrange(len(vizinho))
    bin_origem = vizinho[bin_origem_idx]
    
    if not bin_origem:
        vizinho.pop(bin_origem_idx)
        if not vizinho: return vizinho
        return gerar_vizinho(vizinho, capacidade)
        
    item_idx = random.randrange(len(bin_origem))
    item = bin_origem.pop(item_idx)
    
    if not bin_origem:
        vizinho.pop(bin_origem_idx)

    if vizinho:
        for _ in range(10):
            bin_destino_idx = random.randrange(len(vizinho))
            bin_destino = vizinho[bin_destino_idx]
            
            espaco_utilizado = sum(bin_destino)
            
            if espaco_utilizado + item <= capacidade:
                bin_destino.append(item)
                return vizinho
            
    vizinho.append([item])
    return vizinho

def calcular_custo(bins, capacidade):
    
    num_bins = len(bins)
    custo_desperdicio = 0
    
    for bin_atual in bins:
        espaco_utilizado = sum(bin_atual)
        desperdicio = capacidade - espaco_utilizado
        
        custo_desperdicio += desperdicio ** 2 
        
    custo_total = num_bins * 1000 + custo_desperdicio
    
    return custo_total

def simulated_annealing(result_heuris, caminho_arquivo, nome_arquivo, T_inicial=10000, T_final=1, fator_resfriamento=0.999):
    
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        linhas = [linha.strip() for linha in f.readlines()]

    qtd_pesos = int(linhas[0])
    size_caixas = int(linhas[1])
    pesos_objetos = list(map(int, linhas[2:2 + qtd_pesos]))

    valor_otimo = math.ceil(sum(pesos_objetos) / size_caixas)

    solucao_atual = result_heuris
    custo_atual = calcular_custo(solucao_atual, size_caixas)
    
    melhor_solucao = solucao_atual
    melhor_custo = custo_atual
    
    T = T_inicial

    while T > T_final:
        vizinho = gerar_vizinho(solucao_atual, size_caixas)
        custo_vizinho = calcular_custo(vizinho, size_caixas)
        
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