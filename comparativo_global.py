import os
import csv
from collections import defaultdict

CAMINHO_BASE = "./Resultados" 

PASTAS_ENTRADA = ['first-fit', 'best-fit', 'branch-and-bound', 'simulated-annealing', 'simulated-annealing-multi']

LINHA_OTIMO = 1  
LINHA_RESPOSTA_OBTIDS = 0

ARQUIVO_SAIDA_CSV = 'tabela_comparativa_todos_alg.csv'


def obter_valor_da_linha(caminho_arquivo, numero_linha):
    """Lê o arquivo e retorna o valor na linha especificada (strip)."""
    try:
        with open(caminho_arquivo, 'r') as f:
            linhas = f.readlines()
            if 0 <= numero_linha < len(linhas):
                linha_bruta = linhas[numero_linha].strip()
                valor_obtido = linha_bruta.split(':', 1)[1].strip()
                return valor_obtido
            else:
                return "LINHA_INEXISTENTE"
    except FileNotFoundError:
        return "ARQUIVO_NAO_ENCONTRADO"
    except Exception:
        return "ERRO_LEITURA"

def gerar_tabela_pivot():
    """Realiza a extração e a pivotagem dos dados."""
    
    dados_tabela = defaultdict(dict)
    
    try:
        nomes_arquivos = sorted(os.listdir(os.path.join(CAMINHO_BASE, PASTAS_ENTRADA[0])))
    except FileNotFoundError:
        print(f"Erro: Não foi possível acessar a pasta inicial {PASTAS_ENTRADA[0]}. Verifique CAMINHO_BASE.")
        return
        
    print(f"Total de {len(nomes_arquivos)} arquivos únicos encontrados para processamento.")

    for i, nome_arquivo in enumerate(nomes_arquivos):
        
        caminho_1 = os.path.join(CAMINHO_BASE, PASTAS_ENTRADA[0], nome_arquivo)
        valor_otimo = obter_valor_da_linha(caminho_1, LINHA_OTIMO)
        
        dados_tabela[nome_arquivo]['Caso'] = i
        dados_tabela[nome_arquivo]['Ótimo Teórico'] = valor_otimo
        

        for pasta in PASTAS_ENTRADA:
            caminho_2 = os.path.join(CAMINHO_BASE, pasta, nome_arquivo)
            valor_obtido = obter_valor_da_linha(caminho_2, LINHA_RESPOSTA_OBTIDS)
            
            nome_coluna = f'{pasta}'
            dados_tabela[nome_arquivo][nome_coluna] = valor_obtido

    if dados_tabela:
        campos = ['Caso', 'Ótimo Teórico'] + [f'{p}' for p in PASTAS_ENTRADA]
        
        try:
            with open(ARQUIVO_SAIDA_CSV, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=campos, delimiter=';')
                writer.writeheader()
                
                for registro in dados_tabela.values():
                    writer.writerow(registro)
                    
            print(f"\nA tabela foi salva em '{ARQUIVO_SAIDA_CSV}'.")
        except Exception as e:
            print(f"Erro ao escrever o arquivo CSV: {e}")
    else:
        print("\n Nenhuma comparação realizad")


if __name__ == "__main__":
    gerar_tabela_pivot()