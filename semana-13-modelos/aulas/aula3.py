"""Semana 13 · Aula 3: Avaliação básica dos resultados.

Dados fictícios: Usina Solar Serra Azul, 6 inversores, setembro de 2026, intervalos de 15 minutos.
Rode a partir da raiz do kit:  python aulas/aula3.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.metrics import (ConfusionMatrixDisplay, classification_report, confusion_matrix, f1_score,
                             mean_absolute_error, mean_squared_error, precision_score, r2_score, recall_score)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

pd.set_option("display.width", 130)
pd.set_option("display.max_columns", 16)
COR_TREINO, COR_TESTE = "#257de0", "#f47230"
usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv", parse_dates=["data_hora"])
colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                      "hora_decimal", "potencia_instalada_kwp", "tensao_dc_v", "frequencia_rede_hz"]
atributos_treino, atributos_teste, rotulos_treino, rotulos_teste = train_test_split(
    usina[colunas_preditoras], usina["baixa_performance"], test_size=0.25, random_state=42,
    stratify=usina["baixa_performance"]
)


# ==================================================================
# 1. Os três candidatos: baseline, KNN e árvore
# ==================================================================
print('===== 1. Os três candidatos: baseline, KNN e árvore =====')
modelo_baseline = DummyClassifier(strategy="most_frequent")
modelo_knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
modelo_arvore = DecisionTreeClassifier(max_depth=4, random_state=42)
candidatos = {"baseline": modelo_baseline, "knn": modelo_knn, "arvore": modelo_arvore}
for modelo in candidatos.values():
    modelo.fit(atributos_treino, rotulos_treino)
print("Modelos treinados:", list(candidatos))
print()


# ==================================================================
# 2. Acurácia no treino e no teste (e a armadilha do baseline)
# ==================================================================
print('===== 2. Acurácia no treino e no teste (e a armadilha do baseline) =====')
tabela_acuracia = pd.DataFrame({
    "acuracia_treino": [modelo.score(atributos_treino, rotulos_treino) for modelo in candidatos.values()],
    "acuracia_teste": [modelo.score(atributos_teste, rotulos_teste) for modelo in candidatos.values()],
}, index=list(candidatos)).round(3)
print(tabela_acuracia)
print(f"\nO baseline nunca alerta e mesmo assim acerta {tabela_acuracia.loc['baseline', 'acuracia_teste']:.1%}.")
print()


# ==================================================================
# 3. Matriz de confusão da árvore
# ==================================================================
print('===== 3. Matriz de confusão da árvore =====')
previsoes_arvore = modelo_arvore.predict(atributos_teste)
matriz_arvore = confusion_matrix(rotulos_teste, previsoes_arvore, labels=[0, 1])
print(pd.DataFrame(matriz_arvore, index=["real_normal (0)", "real_baixa (1)"],
                   columns=["previsto_normal (0)", "previsto_baixa (1)"]))
verdadeiro_negativo, falso_positivo, falso_negativo, verdadeiro_positivo = matriz_arvore.ravel()
print(f"\nVN = {verdadeiro_negativo} | FP = {falso_positivo} | FN = {falso_negativo} | VP = {verdadeiro_positivo}")
print()


# ==================================================================
# 4. Precisão, recall e F1 da classe 1, direto da matriz
# ==================================================================
print('===== 4. Precisão, recall e F1 da classe 1, direto da matriz =====')
precisao = verdadeiro_positivo / (verdadeiro_positivo + falso_positivo)
recall = verdadeiro_positivo / (verdadeiro_positivo + falso_negativo)
f1 = 2 * precisao * recall / (precisao + recall)
print(f"Precisão = {verdadeiro_positivo} / ({verdadeiro_positivo} + {falso_positivo}) = {precisao:.3f}")
print(f"Recall   = {verdadeiro_positivo} / ({verdadeiro_positivo} + {falso_negativo}) = {recall:.3f}")
print(f"F1       = 2 x P x R / (P + R) = {f1:.3f}")
print()


# ==================================================================
# 5. Gráfico: matrizes de confusão lado a lado
# ==================================================================
print('===== 5. Gráfico: matrizes de confusão lado a lado =====')
previsoes_knn = modelo_knn.predict(atributos_teste)
figura, eixos = plt.subplots(1, 2, figsize=(10, 4.4))
for eixo, (nome_modelo, previsoes) in zip(eixos, [("KNN (K=5)", previsoes_knn), ("Árvore (max_depth=4)", previsoes_arvore)]):
    ConfusionMatrixDisplay.from_predictions(rotulos_teste, previsoes, labels=[0, 1],
                                            display_labels=["normal (0)", "baixa (1)"],
                                            cmap="Blues", colorbar=False, ax=eixo)
    eixo.set_title(nome_modelo)
    eixo.set_xlabel("Previsto")
    eixo.set_ylabel("Real")
figura.tight_layout()
figura.savefig("figuras/a3_matrizes_confusao.png", dpi=150)
plt.close(figura)
print("Figura salva em figuras/a3_matrizes_confusao.png")
print()


# ==================================================================
# 6. classification_report da árvore
# ==================================================================
print('===== 6. classification_report da árvore =====')
print(classification_report(rotulos_teste, previsoes_arvore, target_names=["normal (0)", "baixa (1)"], digits=3))
print()


# ==================================================================
# 7. classification_report do KNN
# ==================================================================
print('===== 7. classification_report do KNN =====')
print(classification_report(rotulos_teste, previsoes_knn, target_names=["normal (0)", "baixa (1)"], digits=3))
print()


# ==================================================================
# 8. KNN sem padronizar: a escala muda o resultado
# ==================================================================
print('===== 8. KNN sem padronizar: a escala muda o resultado =====')
knn_sem_escala = KNeighborsClassifier(n_neighbors=5).fit(atributos_treino, rotulos_treino)
previsoes_sem_escala = knn_sem_escala.predict(atributos_teste)
comparacao_escala = pd.DataFrame({
    "acuracia": [np.mean(previsoes_sem_escala == rotulos_teste), np.mean(previsoes_knn == rotulos_teste)],
    "recall_classe_1": [recall_score(rotulos_teste, previsoes_sem_escala), recall_score(rotulos_teste, previsoes_knn)],
}, index=["KNN sem padronizar", "KNN padronizado"]).round(3)
print(comparacao_escala)
print()


# ==================================================================
# 9. Olhando os falsos negativos da árvore
# ==================================================================
print('===== 9. Olhando os falsos negativos da árvore =====')
falsos_negativos = usina.loc[atributos_teste.index[(rotulos_teste.to_numpy() == 1) & (previsoes_arvore == 0)],
                             ["inversor", "data_hora", "irradiancia_poa_wm2", "tensao_dc_v", "pr_intervalo"]]
print(f"Intervalos de baixa performance que a árvore deixou passar: {len(falsos_negativos)}")
print(falsos_negativos["inversor"].value_counts().to_string())
print(falsos_negativos.sort_values("data_hora").head(6))
print()


# ==================================================================
# 10. Treino × teste: onde cada modelo começa a decorar (F1 da classe 1)
# ==================================================================
print('===== 10. Treino × teste: onde cada modelo começa a decorar (F1 da classe 1) =====')
linhas_curva = []
for profundidade in [1, 2, 3, 4, 6, 8, 12, None]:
    arvore = DecisionTreeClassifier(max_depth=profundidade, random_state=42).fit(atributos_treino, rotulos_treino)
    linhas_curva.append({"modelo": "arvore", "parametro": f"max_depth={profundidade}",
                         "f1_treino": f1_score(rotulos_treino, arvore.predict(atributos_treino)),
                         "f1_teste": f1_score(rotulos_teste, arvore.predict(atributos_teste))})
for quantidade_vizinhos in [1, 3, 5, 9, 15, 31]:
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=quantidade_vizinhos)).fit(atributos_treino, rotulos_treino)
    linhas_curva.append({"modelo": "knn", "parametro": f"n_neighbors={quantidade_vizinhos}",
                         "f1_treino": f1_score(rotulos_treino, knn.predict(atributos_treino)),
                         "f1_teste": f1_score(rotulos_teste, knn.predict(atributos_teste))})
curva_classificacao = pd.DataFrame(linhas_curva)
curva_classificacao["diferenca"] = curva_classificacao["f1_treino"] - curva_classificacao["f1_teste"]
print(curva_classificacao.round(3).to_string(index=False))
print()


# ==================================================================
# 11. Gráfico: F1 da classe 1 no treino e no teste
# ==================================================================
print('===== 11. Gráfico: F1 da classe 1 no treino e no teste =====')
figura, eixos = plt.subplots(1, 2, figsize=(12, 4.4), sharey=True)
for eixo, nome_modelo, titulo in [(eixos[0], "arvore", "Árvore: mais funda = decora mais"),
                                  (eixos[1], "knn", "KNN: K pequeno = decora mais")]:
    dados_modelo = curva_classificacao[curva_classificacao["modelo"] == nome_modelo]
    rotulos_eixo = dados_modelo["parametro"].str.split("=").str[1]
    posicoes = range(len(dados_modelo))
    eixo.plot(posicoes, dados_modelo["f1_treino"], marker="o", color=COR_TREINO, linewidth=2, markersize=6, label="Treino")
    eixo.plot(posicoes, dados_modelo["f1_teste"], marker="s", color=COR_TESTE, linewidth=2, markersize=6, label="Teste")
    eixo.set_xticks(list(posicoes))
    eixo.set_xticklabels(rotulos_eixo)
    eixo.set_xlabel("max_depth" if nome_modelo == "arvore" else "n_neighbors (K)")
    eixo.set_title(titulo)
    eixo.grid(alpha=0.25)
    eixo.spines[["top", "right"]].set_visible(False)
eixos[0].set_ylabel("F1 da classe 1 (baixa performance)")
eixos[0].legend(frameon=False)
figura.tight_layout()
figura.savefig("figuras/a3_curvas_treino_teste.png", dpi=150)
plt.close(figura)
print("Figura salva em figuras/a3_curvas_treino_teste.png")
print()


# ==================================================================
# 12. Regressão: MAE, RMSE e R² no treino e no teste
# ==================================================================
print('===== 12. Regressão: MAE, RMSE e R² no treino e no teste =====')
colunas_clima = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                 "hora_decimal", "potencia_instalada_kwp"]
clima_treino, clima_teste, potencia_treino, potencia_teste = train_test_split(
    usina[colunas_clima], usina["potencia_ativa_kw"], test_size=0.25, random_state=42
)
def medir_regressor(nome, modelo):
    modelo.fit(clima_treino, potencia_treino)
    previsto_treino, previsto_teste = modelo.predict(clima_treino), modelo.predict(clima_teste)
    return {"modelo": nome,
            "mae_treino": mean_absolute_error(potencia_treino, previsto_treino),
            "mae_teste": mean_absolute_error(potencia_teste, previsto_teste),
            "rmse_teste": np.sqrt(mean_squared_error(potencia_teste, previsto_teste)),
            "r2_teste": r2_score(potencia_teste, previsto_teste)}

linhas_regressao = [medir_regressor("baseline (média)", DummyRegressor(strategy="mean"))]
for quantidade_vizinhos in [1, 3, 9, 15, 31]:
    linhas_regressao.append(medir_regressor(f"knn K={quantidade_vizinhos}",
                                            make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=quantidade_vizinhos))))
for profundidade in [2, 4, 8, 12, None]:
    linhas_regressao.append(medir_regressor(f"arvore max_depth={profundidade}",
                                            DecisionTreeRegressor(max_depth=profundidade, random_state=42)))
print(pd.DataFrame(linhas_regressao).round(3).to_string(index=False))
print()


# ==================================================================
# 13. Onde o regressor erra: resíduo médio por inversor
# ==================================================================
print('===== 13. Onde o regressor erra: resíduo médio por inversor =====')
regressor_escolhido = DecisionTreeRegressor(max_depth=8, random_state=42).fit(clima_treino, potencia_treino)
analise_residuos = usina.loc[clima_teste.index, ["inversor"]].copy()
analise_residuos["residuo_kw"] = potencia_teste - regressor_escolhido.predict(clima_teste)
print(analise_residuos.groupby("inversor")["residuo_kw"].agg(residuo_medio="mean",
                                                             erro_absoluto=lambda residuos: residuos.abs().mean()).round(2))
print()


# ==================================================================
# 14. Quadro final do detector de baixa performance
# ==================================================================
print('===== 14. Quadro final do detector de baixa performance =====')
melhor_knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=9)).fit(atributos_treino, rotulos_treino)
finalistas = {"baseline": modelo_baseline, "knn K=9": melhor_knn, "arvore max_depth=4": modelo_arvore}
linhas_quadro = []
for nome_modelo, modelo in finalistas.items():
    previsto_teste = modelo.predict(atributos_teste)
    linhas_quadro.append({"modelo": nome_modelo,
                          "precisao_1": precision_score(rotulos_teste, previsto_teste, zero_division=0),
                          "recall_1": recall_score(rotulos_teste, previsto_teste),
                          "f1_treino": f1_score(rotulos_treino, modelo.predict(atributos_treino)),
                          "f1_teste": f1_score(rotulos_teste, previsto_teste),
                          "alarmes_falsos": int(((previsto_teste == 1) & (rotulos_teste.to_numpy() == 0)).sum()),
                          "falhas_perdidas": int(((previsto_teste == 0) & (rotulos_teste.to_numpy() == 1)).sum())})
print(pd.DataFrame(linhas_quadro).set_index("modelo").round(3))
print()
