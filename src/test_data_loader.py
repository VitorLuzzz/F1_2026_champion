import data_loader 
from  data_loader import get_race_results
import sys
import requests


if __name__=="__main__":
    try:
        print("Iniciando a execução no arquivo 'test_data_loader.py'")

        temporada_alvo = 2024
        df_resultados = get_race_results(temporada_alvo)

        print(f"Coleta concluida para {temporada_alvo}.")
        print(f"Total de {len(df_resultados)} resultados encontrados")


        print("\nPrimeiros 5 resultados:")
        print(df_resultados.head())


    except requests.exceptions.RequestException as e:
        print(f"Ocorreu um erro de rede ou na API: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
        sys.exit(1)


