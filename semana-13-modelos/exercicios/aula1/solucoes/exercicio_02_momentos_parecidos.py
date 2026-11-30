"""Exercício 2: KNN de regressão feito à mão, com e sem padronizar."""
import numpy as np
import pandas as pd

usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_clima = ["irradiancia_poa_wm2", "temperatura_modulo_c", "hora_decimal"]
historico_inv02 = usina[usina["inversor"] == "INV-02"].reset_index(drop=True)
momento_novo = pd.Series({"irradiancia_poa_wm2": 600.0, "temperatura_modulo_c": 30.0, "hora_decimal": 9.0})

medias = historico_inv02[colunas_clima].mean()
desvios = historico_inv02[colunas_clima].std()
distancia_bruta = np.sqrt(((historico_inv02[colunas_clima] - momento_novo) ** 2).sum(axis=1))
distancia_padronizada = np.sqrt((((historico_inv02[colunas_clima] - medias) / desvios
                                  - (momento_novo - medias) / desvios) ** 2).sum(axis=1))

for nome_distancia, distancia in [("sem padronizar", distancia_bruta), ("padronizada", distancia_padronizada)]:
    print(f"Distância {nome_distancia}:")
    for quantidade_vizinhos in [3, 5, 9]:
        posicoes = distancia.nsmallest(quantidade_vizinhos).index
        previsao = historico_inv02.loc[posicoes, "potencia_ativa_kw"].mean()
        horas = historico_inv02.loc[posicoes, "hora_decimal"]
        print(f"  K={quantidade_vizinhos}: previsão = {previsao:5.1f} kW | horas dos vizinhos de {horas.min():.2f} a {horas.max():.2f}")
