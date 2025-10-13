import os, math


def menu():
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1. Escolher caso teste")
        print("2. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("Esclha um caso teste de 0 a 3839")
            try:
                a = int(input("nº caso de teste: "))
                algoritmo(a)

            except ValueError:
                print("Valor inválido. Tente novamente")

        elif opcao == "2":
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida! Tente novamente.")


# Executar o menu
    
def algoritmo(n):
    pasta = "./Randomly_Generated"

    arquivos_txt = sorted([arq for arq in os.listdir(pasta) if arq.endswith(".txt")])

    if n < 0 or n >= len(arquivos_txt):
        print(f"Erro: índice {n} fora do intervalo (0 a {len(arquivos_txt)-1})")
        return

    nome_arquivo = arquivos_txt[n]
    caminho_completo = os.path.join(pasta, nome_arquivo)

    with open(caminho_completo, "r", encoding="utf-8") as f:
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
        f.write(f"Resultado esperado para o número mínimo de caixas: {valor_otimo}\n")
        f.write(f"Capacidade máxima das caixas: {size_caixas}\n")

        f.write("Distribuição dos pesos nas caixas:\n")
        for i, lista in enumerate(caixas_listagem, start=1):
            f.write(f"Caixa {i}: {lista} (total = {caixas[i-1]})\n")

    print(f"Caso de teste: {nome_arquivo}")
    print(f"Resultado salvo em: {caminho_arquivo}")
    print(f"Número de caixas obtido: {len(caixas)}")
    print(f"Resultado esperado para o número mínimo de caixas: {valor_otimo}\n")
    print(f"Capacidade máxima das caixas: {size_caixas}\n")

    escolha = input("\nDeseja visualizar a listagem das caixas? (s/n): ").strip().lower()
    if escolha == "s":
        print("\n--- Distribuição dos pesos nas caixas ---")
        for i, lista in enumerate(caixas_listagem, start=1):
            print(f"Caixa {i}: {lista} (total = {caixas[i-1]})")
    else:
        print("Voltando ao menu principal.")

menu()