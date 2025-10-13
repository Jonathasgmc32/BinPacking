import os
from best_fit import best_fit
from first_fit import first_fit

def escolher_arquivo():
    pasta = "./Randomly_Generated"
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
    print("3. Ambos")

    opcao = input("Escolha: ").strip()
    if opcao not in {"1", "2", "3"}:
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
