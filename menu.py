import os
from best_fit import best_fit
from first_fit import first_fit
from branch__bound_bin import branch_and_bound
from sim_annealing import simulated_annealing
from sim_annealing_multi import simulated_annealing_multi


def escolher_arquivo():
    #pasta = "./Randomly_Generated"
    pasta = "./Testes_Selecionados/"
    arquivos = sorted([arq for arq in os.listdir(pasta) if arq.endswith(".txt")])

    print("\n=== ESCOLHER CASO DE TESTE ===")
    print(f"Há {len(arquivos)} casos disponíveis (0 a {len(arquivos)-1})")
    
    try:
        n = int(input("Digite o número do caso de teste: "))
        if n < 0 or n >= len(arquivos):
            print("Número fora do intervalo.")
            return None, None
        nome_arquivo = arquivos[n]
        return os.path.join(pasta, nome_arquivo), nome_arquivo
    except ValueError:
        print("Entrada inválida.")
        return None, None


def executar_algoritmo(caminho, nome):
    print("\n=== ESCOLHER ALGORITMO ===")
    print("1. Best Fit")
    print("2. First Fit")
    print("3. Best Fit e First Fit")
    print("4. Branch and Bound")
    print("5. (NOVO) Simulated Annealing")
    print("6. (NOVO) Simulated Annealing 100x")

    opcao = input("Escolha: ").strip()
    if opcao not in {"1", "2", "3", "4", "5", "6"}:
        print("Opção inválida.")
        return

    if opcao in {"1", "3"}:
        caixas, otimo, cap, pesos, listas, saida = best_fit(caminho, nome)
        print(f"\n[Best Fit] Resultado salvo em: {saida}")
        print(f"Caixas usadas: {caixas} | Ótimo: {otimo} | Capacidade: {cap}")

    if opcao in {"2", "3"}:
        caixas, otimo, cap, pesos, listas, saida = first_fit(caminho, nome)
        print(f"\n[First Fit] Resultado salvo em: {saida}")
        print(f"Caixas usadas: {caixas} | Ótimo: {otimo} | Capacidade: {cap}")
    if opcao in {"4"}:
        caixas, otimo, cap, pesos, listas, saida = first_fit(caminho, nome)
        caixas3, otimo3, cap3, pesos3, listas3, saida3 = best_fit(caminho, nome)
        caixas2, otimo2, cap2, saida2, qtd_result = branch_and_bound(caminho, nome, listas, listas3)
        if qtd_result > 0:
            print(f"\n[Branch and Bound] Resultado salvo em: {saida2}")
            print(f"Caixas usadas: {caixas2} | Ótimo: {otimo2} | Capacidade: {cap2}")
        else:
            print("Branch and Bound não encontrou um resultado melhor que as heuristicas (limite Superior)")
            print("Exibindo Resultado das Heuristicas:")
            print(f"\n[Best Fit] Resultado salvo em: {saida3}")
            print(f"Caixas usadas: {caixas3} | Ótimo: {otimo3} | Capacidade: {cap3}")
            print(f"\n[First Fit] Resultado salvo em: {saida}")
            print(f"Caixas usadas: {caixas} | Ótimo: {otimo} | Capacidade: {cap}")
    if opcao in {"5"}:
        caixas, otimo, cap, pesos, listas, saida = best_fit(caminho, nome)
        saida2, caixas2, otimo2, cap2 = simulated_annealing(listas, caminho, nome)
        print(f"\n[Simulated Annealing] Resultado salvo em: {saida2}")
        print(f"Caixas usadas: {caixas2} | Ótimo: {otimo2} | Capacidade: {cap2}")
    if opcao in {"6"}:
        caixas, otimo, cap, pesos, listas, saida = best_fit(caminho, nome)
        saida2, caixas2, otimo2, cap2, t1, t2 = simulated_annealing_multi(listas, caminho, nome)
        print(f"\n[Simulated Annealing] Resultado salvo em: {saida2}")
        print(f"Caixas usadas: {caixas2} | Ótimo: {otimo2} | Capacidade: {cap2}")
        print(f"Tempo Total: {t2} | Tempo médio: {t1} | Quantidade de execuções: {100}")




def menu():
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1. Escolher caso de teste e executar algoritmo")
        print("2. Sair")

        opcao = input("Opção: ").strip()

        if opcao == "1":
            caminho, nome = escolher_arquivo()
            if caminho:
                executar_algoritmo(caminho, nome)
        elif opcao == "2":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
