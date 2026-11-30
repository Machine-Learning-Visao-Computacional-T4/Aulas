"""Exercício 11: regressão, treino × teste ao variar K e max_depth."""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

pd.set_option("display.width", 160)
pd.set_option("display.max_columns", 12)
usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_clima = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                 "hora_decimal", "potencia_instalada_kwp"]
clima_treino, clima_teste, potencia_treino, potencia_teste = train_test_split(
    usina[colunas_clima], usina["potencia_ativa_kw"], test_size=0.25, random_state=42)

linhas = []
configuracoes = [(f"knn K={vizinhos}", make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=vizinhos)))
                 for vizinhos in [1, 3, 9, 15]]
configuracoes += [(f"arvore max_depth={profundidade}", DecisionTreeRegressor(max_depth=profundidade, random_state=42))
                  for profundidade in [3, 6, 10, None]]
for nome, modelo in configuracoes:
    modelo.fit(clima_treino, potencia_treino)
    previsto_treino, previsto_teste = modelo.predict(clima_treino), modelo.predict(clima_teste)
    linhas.append({"modelo": nome,
                   "mae_treino": mean_absolute_error(potencia_treino, previsto_treino),
                   "mae_teste": mean_absolute_error(potencia_teste, previsto_teste),
                   "rmse_treino": np.sqrt(mean_squared_error(potencia_treino, previsto_treino)),
                   "rmse_teste": np.sqrt(mean_squared_error(potencia_teste, previsto_teste)),
                   "r2_treino": r2_score(potencia_treino, previsto_treino),
                   "r2_teste": r2_score(potencia_teste, previsto_teste)})
tabela = pd.DataFrame(linhas).set_index("modelo")
tabela["diferenca_mae"] = tabela["mae_teste"] - tabela["mae_treino"]
print(tabela.round(3))
print(f"\nMenor MAE no teste: {tabela['mae_teste'].idxmin()}")
