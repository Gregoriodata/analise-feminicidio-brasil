import pandas as pd
import requests

def fetch_detalhes_tema(tema_id):
    # Agora a função aceita o id_tema entre os parênteses
    url = f"https://www.ipea.gov.br/atlasviolencia/api/v1/series/{tema_id}"

    # Busca os dados e já transforma em DataFrame
    response = requests.get(url)
    data = response.json()


    if isinstance(data, dict):
        # Tenta pegar a primeira lista que encontrar dentro do dicionário
        # Muitas APIs usam chaves como 'values', 'series' ou 'data'
        df = pd.DataFrame(data.get('series', data)) 
    else:
        df = pd.DataFrame(data)
    print(f"--- Planilha do Tema {tema_id} ---")
    print(df.head()) # Mostra as primeiras 5 linhas como tabela
    
    # Para salvar como CSV de verdade:
    # df.to_csv("dados_atlas.csv", index=False)
if __name__ == "__main__":
    # Agora sim, passamos o 61 para a função
    fetch_detalhes_tema(61)