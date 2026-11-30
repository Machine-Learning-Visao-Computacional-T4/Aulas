"""Exercício 8 (Pull Request): a geração esperada de cada inversor para amanhã."""
import os

import pandas as pd
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

pd.set_option("display.width", 120)
usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
previsao_tempo = pd.read_csv("arquivos/previsao_tempo_2026-10-01.csv")
colunas_clima = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                 "hora_decimal", "potencia_instalada_kwp"]
clima_treino, clima_teste, potencia_treino, potencia_teste = train_test_split(
    usina[colunas_clima], usina["potencia_ativa_kw"], test_size=0.25, random_state=42)

regressores = {"knn": make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=9)),
               "arvore": DecisionTreeRegressor(max_depth=8, random_state=42)}
for nome_modelo, regressor in regressores.items():
    regressor.fit(clima_treino, potencia_treino)
    print(f"MAE no teste ({nome_modelo}): {mean_absolute_error(potencia_teste, regressor.predict(clima_teste)):.2f} kW")

potencias_instaladas = usina.groupby("inversor")["potencia_instalada_kwp"].first()
linhas_energia = []
for inversor, potencia_instalada in potencias_instaladas.items():
    entrada = previsao_tempo.assign(potencia_instalada_kwp=potencia_instalada)[colunas_clima]
    linha = {"inversor": inversor, "potencia_instalada_kwp": potencia_instalada}
    for nome_modelo, regressor in regressores.items():
        linha[f"energia_{nome_modelo}_kwh"] = regressor.predict(entrada).sum() * 0.25
    linhas_energia.append(linha)
energia_amanha = pd.DataFrame(linhas_energia).round(1)
print("\nEnergia esperada em 01/10/2026:")
print(energia_amanha.to_string(index=False))

pasta_saida = "exercicios/aula2/solucoes/saidas"
os.makedirs(pasta_saida, exist_ok=True)
energia_amanha.to_csv(f"{pasta_saida}/energia_esperada_2026-10-01.csv", index=False)
print(f"\nArquivo salvo em {pasta_saida}/energia_esperada_2026-10-01.csv")
