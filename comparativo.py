import os, csv, math
from first_fit import first_fit
from best_fit import best_fit

def gerar_comparativo():
    pasta = "./Randomly_Generated"
    arquivos = sorted([arq for arq in os.listdir(pasta) if arq.endswith(".txt")])

    resultados = []
    for i, nome in enumerate(arquivos):
        caminho = os.path.join(pasta, nome)

        # Ler dados
        with open(caminho, "r", encoding="utf-8") as f:
            linhas = [linha.strip() for linha in f.readlines()]
        qtd_pesos = int(linhas[0])
        capacidade = int(linhas[1])
        pesos = list(map(int, linhas[2:2 + qtd_pesos]))
        otimo = math.ceil(sum(pesos) / capacidade)

        # Executa ambos os algoritmos
        caixas_ff, *_ = first_fit(caminho, nome)
        caixas_bf, *_ = best_fit(caminho, nome)

        eficiencia_ff = (caixas_ff / otimo) * 100
        eficiencia_bf = (caixas_bf / otimo) * 100

        resultados.append({
            "Caso": i,
            "Ótimo": otimo,
            "FF": caixas_ff,
            "BF": caixas_bf,
            "FF/Ótimo (%)": round(eficiencia_ff, 2),
            "BF/Ótimo (%)": round(eficiencia_bf, 2),
            "Melhor": "FF" if eficiencia_ff < eficiencia_bf else "BF" if eficiencia_bf < eficiencia_ff else "Empate"
        })

    # Exporta para CSV
    os.makedirs("./Resultados", exist_ok=True)
    with open("./Resultados/comparativo.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=resultados[0].keys())
        writer.writeheader()
        writer.writerows(resultados)

    print("Arquivo de comparação salvo em ./Resultados/comparativo.csv")

if __name__ == "__main__":
    gerar_comparativo()
