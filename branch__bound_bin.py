import math, os, time

def branch_and_bound(caminho_arquivo, nome_arquivo, lista_first, lista_best):
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        linhas = [linha.strip() for linha in f.readlines()]

    qtd_pesos = int(linhas[0])
    size_caixas = int(linhas[1])
    pesos_objetos = list(map(int, linhas[2:2 + qtd_pesos]))

    # Ordenação decrescente
    pesos_objetos.sort(reverse=True)

    # Valor ótimo teórico
    valor_otimo = math.ceil(sum(pesos_objetos) / size_caixas)

    # Melhor limite superior das Heurísticas, passadas por parâmetro
    global limite_superior_atual, caixas_listagem, vistos, inicio, tempoMax, tempoEsgotado
    limite_superior_atual = max(len(lista_first), len(lista_best))
    caixas_listagem = []
    vistos = set()

    inicio = time.time()
    tempoMax = 60
    tempoEsgotado = False

    branch(pesos_objetos, size_caixas, 0, [])

    if tempoEsgotado == True:
        print("Tempo esgotado, Branch and Bound encerrado")
    
    pasta_saida = "./Resultados/branch-and-bound"
    nome_base, _ = os.path.splitext(nome_arquivo)
    nome_saida = f"{nome_base}_resultado.txt"
    os.makedirs(pasta_saida, exist_ok=True)

    caminho_arquivo = os.path.join(pasta_saida, nome_saida)

    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        f.write(f"Número de caixas obtido: {limite_superior_atual}\n")
        f.write(f"Resultado esperado (ótimo): {valor_otimo}\n")
        f.write(f"Capacidade das caixas: {size_caixas}\n\n")
        f.write("Distribuição:\n")
        if len(caixas_listagem) > 0:
            for i, lista in enumerate(caixas_listagem, start=1):
                f.write(f"Caixa {i}: {lista} (total = {sum(lista)})\n")
        elif (len(lista_first) < len(lista_best)):
            for i, lista in enumerate(lista_first, start=1):
                f.write(f"Caixa {i}: {lista} (total = {sum(lista)})\n")
        else:
            for i, lista in enumerate(lista_best, start=1):
                f.write(f"Caixa {i}: {lista} (total = {sum(lista)})\n")
    return limite_superior_atual, valor_otimo, size_caixas, caminho_arquivo, len(caixas_listagem)


def branch(param_items, capacity, index, caixas):
    global limite_superior_atual, caixas_listagem, vistos, inicio, tempoMax, tempoEsgotado

    if index == len(param_items):
        if len(caixas) < limite_superior_atual:
            limite_superior_atual = len(caixas)
            caixas_listagem = [list(c) for c in caixas]
        return
    
    if time.time() - inicio > tempoMax:
        tempoEsgotado = True
        return

    # Poda por limite inferior
    espaco_livre = sum(max(0, capacity - sum(b)) for b in caixas)
    peso_restante = sum(param_items[index:])
    futuro_minimo = len(caixas) + math.ceil(max(0, peso_restante - espaco_livre) / capacity)
    if futuro_minimo >= limite_superior_atual:
        return

    # Poda por simetria
    estado = (index, tuple(sorted(capacity - sum(b) for b in caixas)))
    if estado in vistos:
        return
    vistos.add(estado)

    item = param_items[index]

    # Poda por dominância (subconjunto)
    usados = set()
    for b in caixas:
        espaco_restante = capacity - sum(b)
        if espaco_restante in usados:
            continue
        usados.add(espaco_restante)

        if sum(b) + item <= capacity:
            b.append(item)
            branch(param_items, capacity, index + 1, caixas)
            b.pop()

    # Possibilidade de nova caixa, se ainda for abaixo do melhor resultado atual
    if len(caixas) + 1 < limite_superior_atual:
        caixas.append([item])
        branch(param_items, capacity, index + 1, caixas)
        caixas.pop()
