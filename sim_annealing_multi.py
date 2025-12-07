import random, math, os, time

def gerar_vizinho(solucao_atual, capacidade):
    vizinho = [list(b) for b in solucao_atual] 
    bin_escolhida_idx = random.randrange(len(vizinho))
    bin_escolhida = vizinho[bin_escolhida_idx]
    vizinho.pop(bin_escolhida_idx)
    size_for = len(bin_escolhida)

    for i in range(size_for):
        candidatas_add = []
        for j, box in enumerate(vizinho):
            if (capacidade - sum(box)) >= bin_escolhida[i]:
                candidatas_add.append(j)
        if len(candidatas_add) > 0:
            idx_add = candidatas_add[random.randrange(len(candidatas_add))]
            vizinho[idx_add].append(bin_escolhida[i])
            bin_escolhida[i] = 0
    restantes = [item for item in bin_escolhida if item != 0]
    if len(restantes) > 0:
        vizinho.append(restantes)
    return vizinho

def calcular_custo(bins, capacidade, qtd_caixas_heuris):
    
    max_caixas = qtd_caixas_heuris
    pesoQC = 0.7
    pesoDesp = 0.3
    num_bins = len(bins)
    capacMax = capacidade * num_bins

    
    desperdicio_total = 0
    
    for bin_atual in bins:
        espaco_utilizado = sum(bin_atual)
        desperdicio = capacidade - espaco_utilizado
        
        desperdicio_total += desperdicio
        
    custo_tamanho = pesoQC * (num_bins/max_caixas)
    custo_desperdicio = pesoDesp * (desperdicio_total/capacMax)
    return custo_tamanho + custo_desperdicio

def simulated_annealing_multi(result_heuris, caminho_arquivo, nome_arquivo, T_inicial=10000, T_final=1, fator_resfriamento=0.999):
    
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        linhas = [linha.strip() for linha in f.readlines()]

    qtd_pesos = int(linhas[0])
    size_caixas = int(linhas[1])
    pesos_objetos = list(map(int, linhas[2:2 + qtd_pesos]))
    qtd_caixas_heuris = len(result_heuris)

    valor_otimo = math.ceil(sum(pesos_objetos) / size_caixas)

    solucao_atual = result_heuris
    custo_atual = calcular_custo(solucao_atual, size_caixas, qtd_caixas_heuris)
    
    melhor_solucao = solucao_atual
    melhor_custo = custo_atual
    melhor_solucao_global = solucao_atual
    melhor_custo_global = custo_atual
    tempo_total = 0
    tempo_medio = 0
    solucoes_achadas = []
    tamanhos_solucoes = []

    inicio_global = time.time()
    for i in range(50):
        inicio_unico = time.time()
        T = T_inicial
        solucao_atual = result_heuris
        custo_atual = calcular_custo(solucao_atual, size_caixas, qtd_caixas_heuris)
        melhor_solucao = solucao_atual
        melhor_custo = custo_atual

        while T > T_final:
            vizinho = gerar_vizinho(solucao_atual, size_caixas)
            custo_vizinho = calcular_custo(vizinho, size_caixas, qtd_caixas_heuris)
            
            delta_custo = custo_vizinho - custo_atual
            
            if delta_custo < 0:
                solucao_atual = vizinho
                custo_atual = custo_vizinho
                
                if custo_atual < melhor_custo:
                    melhor_custo = custo_atual
                    melhor_solucao = [list(b) for b in vizinho]
                    
            else:
                probabilidade = math.exp(-delta_custo / T)
                p = random.random()
                if p < probabilidade:
                    solucao_atual = vizinho
                    custo_atual = custo_vizinho
                    
            T *= fator_resfriamento
        if melhor_custo < melhor_custo_global:
            melhor_custo_global = melhor_custo
            melhor_solucao_global = melhor_solucao
        final_unico = time.time()
        tempo_medio = tempo_medio + (final_unico - inicio_unico)
        solucoes_achadas.append(melhor_solucao)
        tamanhos_solucoes.append(len(melhor_solucao))
    final_global = time.time()
    tempo_total = final_global - inicio_global
    tempo_medio = tempo_medio/50
    quantidade_otima_teorica = tamanhos_solucoes.count(valor_otimo)
    quantidade_otima_heus = tamanhos_solucoes.count(len(result_heuris))
    quantidade_melhor_SA = tamanhos_solucoes.count(min(tamanhos_solucoes))
    afastamento_melhor = len(melhor_solucao_global)/valor_otimo
    media_results = sum(tamanhos_solucoes)/len(tamanhos_solucoes)
    afastamento_melhor_medias = media_results/valor_otimo

    
    pasta_saida = "./Resultados/simulated-annealing-multi"
    nome_base, _ = os.path.splitext(nome_arquivo)
    nome_saida = f"{nome_base}_resultado.txt"
    os.makedirs(pasta_saida, exist_ok=True)

    caminho_arquivo = os.path.join(pasta_saida, nome_saida)

    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        f.write(f"Melhor número de caixas obtido: {len(melhor_solucao_global)}\n")
        f.write(f"Média do número de caixas obtido: {media_results}\n")
        f.write(f"Resultado esperado (ótimo): {valor_otimo}\n")
        f.write(f"Taxa de afastamento (melhor solução): {afastamento_melhor}\n")
        f.write(f"Taxa de afastamento (média soluções): {afastamento_melhor_medias}\n")
        f.write(f"Quantidade de ótimas (teóricas) encontradas: {quantidade_otima_teorica}\n")
        f.write(f"Quantidade de ótimas (heurística) encontradas: {quantidade_otima_heus}\n")
        f.write(f"Quantidade encontrada do melhor resultado obtido: {quantidade_melhor_SA}\n")
        f.write(f"Capacidade das caixas: {size_caixas}\n")
        f.write(f"Tempo de execução: {tempo_total}\n")
        f.write(f"Tempo médio de cada operação: {tempo_medio}\n")
        f.write("Distribuição da melhor solução encontrada:\n")
        for i, lista in enumerate(melhor_solucao_global, start=1):
            f.write(f"Caixa {i}: {lista} (total = {sum(lista)})\n")
        
    return caminho_arquivo, len(melhor_solucao_global), valor_otimo, size_caixas, tempo_medio, tempo_total