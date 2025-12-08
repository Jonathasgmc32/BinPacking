import os
from best_fit import best_fit
from first_fit import first_fit
from branch__bound_bin import branch_and_bound
from sim_annealing import simulated_annealing
from sim_annealing_multi import simulated_annealing_multi


def escolher_arquivo(num):
    #pasta = "./Randomly_Generated"
    pasta = "./Testes_Selecionados/"
    arquivos = sorted([arq for arq in os.listdir(pasta) if arq.endswith(".txt")])
    
    try:
        n = num
        if n < 0 or n >= len(arquivos):
            print("Número fora do intervalo.")
            return None, None
        nome_arquivo = arquivos[n]
        return os.path.join(pasta, nome_arquivo), nome_arquivo
    except ValueError:
        print("Entrada inválida.")
        return None, None


def executar_algoritmo(caminho, nome):
    caixas, otimo, cap, pesos, listas, saida = best_fit(caminho, nome)
    saida2, caixas2, otimo2, cap2 = simulated_annealing(listas, caminho, nome)
    return



def menu():
    for i in range(0, 480):
        caminho, nome = escolher_arquivo(i)
        if caminho:
            executar_algoritmo(caminho, nome)
            print(f"Caso {i} completo")

if __name__ == "__main__":
    menu()
