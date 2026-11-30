"""Semana 13 · Aula 2: Separação treino/teste e treinamento do modelo.

Dados fictícios: Usina Solar Serra Azul, 6 inversores, setembro de 2026, intervalos de 15 minutos.
Rode a partir da raiz do kit:  python aulas/aula2.py
"""
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor, export_text, plot_tree

pd.set_option("display.width", 130)
pd.set_option("display.max_columns", 16)
usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv", parse_dates=["data_hora"])


# ==================================================================
# 1. Vazamento: uma coluna que já contém a resposta
# ==================================================================
print('===== 1. Vazamento: uma coluna que já contém a resposta =====')
colunas_com_vazamento = ["irradiancia_poa_wm2", "hora_decimal", "pr_intervalo"]
arvore_vazada = DecisionTreeClassifier(max_depth=2, random_state=42)
arvore_vazada.fit(usina[colunas_com_vazamento], usina["baixa_performance"])
print(f"Acurácia: {arvore_vazada.score(usina[colunas_com_vazamento], usina['baixa_performance']):.1%}")
print(export_text(arvore_vazada, feature_names=colunas_com_vazamento))
print()


# ==================================================================
# 2. Separando o que o modelo pode ver (atributos) do que ele deve prever (rótulo)
# ==================================================================
print('===== 2. Separando o que o modelo pode ver (atributos) do que ele deve prever (rótulo) =====')
colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                      "hora_decimal", "potencia_instalada_kwp", "tensao_dc_v", "frequencia_rede_hz"]
colunas_proibidas = ["potencia_ativa_kw", "pr_intervalo"]
atributos = usina[colunas_preditoras]
rotulos = usina["baixa_performance"]
print("atributos:", atributos.shape, "| rotulos:", rotulos.shape)
print("Fora do modelo (carregam a própria geração):", colunas_proibidas)
print()


# ==================================================================
# 3. train_test_split: 75% para treinar, 25% guardados para a prova
# ==================================================================
print('===== 3. train_test_split: 75% para treinar, 25% guardados para a prova =====')
atributos_treino, atributos_teste, rotulos_treino, rotulos_teste = train_test_split(
    atributos, rotulos, test_size=0.25, random_state=42, stratify=rotulos
)
print("Treino:", atributos_treino.shape, "| Teste:", atributos_teste.shape)
print("Primeiros índices do teste:", list(atributos_teste.index[:6]))
print()


# ==================================================================
# 4. stratify: a mesma proporção de baixa performance nas duas partes
# ==================================================================
print('===== 4. stratify: a mesma proporção de baixa performance nas duas partes =====')
_, _, _, rotulos_teste_sem_estrato = train_test_split(atributos, rotulos, test_size=0.25, random_state=42)
comparacao_proporcoes = pd.DataFrame({
    "dataset_completo": [rotulos.mean()],
    "treino_com_stratify": [rotulos_treino.mean()],
    "teste_com_stratify": [rotulos_teste.mean()],
    "teste_sem_stratify": [rotulos_teste_sem_estrato.mean()],
}, index=["proporcao_de_1"]).round(4)
print(comparacao_proporcoes.T)
print()


# ==================================================================
# 5. random_state: mesma semente, mesma divisão
# ==================================================================
print('===== 5. random_state: mesma semente, mesma divisão =====')
primeira_divisao = train_test_split(atributos, rotulos, test_size=0.25, random_state=42, stratify=rotulos)[1]
segunda_divisao = train_test_split(atributos, rotulos, test_size=0.25, random_state=42, stratify=rotulos)[1]
print("Os mesmos intervalos no teste?", primeira_divisao.index.equals(segunda_divisao.index))
print()


# ==================================================================
# 6. Vazamento na escala: o padronizador não pode espiar o teste
# ==================================================================
print('===== 6. Vazamento na escala: o padronizador não pode espiar o teste =====')
padronizador_vazado = StandardScaler().fit(atributos)              # errado: viu todos os intervalos
padronizador_correto = StandardScaler().fit(atributos_treino)      # certo: só o treino
print(pd.DataFrame({"media_com_teste": padronizador_vazado.mean_,
                    "media_so_treino": padronizador_correto.mean_},
                   index=colunas_preditoras).round(3))
print()


# ==================================================================
# 7. Treinando o KNN dentro de um Pipeline (padronizar + classificar)
# ==================================================================
print('===== 7. Treinando o KNN dentro de um Pipeline (padronizar + classificar) =====')
modelo_knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
modelo_knn.fit(atributos_treino, rotulos_treino)
print(modelo_knn)
etapa_knn = modelo_knn.named_steps["kneighborsclassifier"]
print("Intervalos guardados na memória do KNN:", etapa_knn.n_samples_fit_)
print("Classes que ele conhece:", etapa_knn.classes_.tolist())
print()


# ==================================================================
# 8. Prevendo intervalos que o modelo nunca viu
# ==================================================================
print('===== 8. Prevendo intervalos que o modelo nunca viu =====')
previsoes_knn = modelo_knn.predict(atributos_teste)
probabilidades_knn = modelo_knn.predict_proba(atributos_teste)[:, 1]
amostra_teste = pd.DataFrame({"inversor": usina.loc[atributos_teste.index, "inversor"],
                              "real": rotulos_teste, "previsto_knn": previsoes_knn,
                              "prob_baixa_perf": probabilidades_knn})
print(pd.concat([amostra_teste[amostra_teste["real"] == 0].head(4), amostra_teste[amostra_teste["real"] == 1].head(4)]))
print()


# ==================================================================
# 9. Por que o KNN decidiu assim? Olhando os 5 vizinhos
# ==================================================================
print('===== 9. Por que o KNN decidiu assim? Olhando os 5 vizinhos =====')
posicao_exemplo = int((rotulos_teste.to_numpy() == 1).argmax())
intervalo_consultado = atributos_teste.iloc[[posicao_exemplo]]
intervalo_padronizado = modelo_knn.named_steps["standardscaler"].transform(intervalo_consultado)
distancias_vizinhos, posicoes_vizinhos = etapa_knn.kneighbors(intervalo_padronizado)
vizinhos = usina.loc[atributos_treino.index[posicoes_vizinhos[0]],
                     ["inversor", "data_hora", "irradiancia_poa_wm2", "tensao_dc_v", "baixa_performance"]].copy()
vizinhos["distancia"] = distancias_vizinhos[0].round(2)
print("Intervalo consultado:", usina.loc[intervalo_consultado.index[0], ["inversor", "data_hora"]].tolist(),
      "| real:", rotulos_teste.iloc[posicao_exemplo])
print(vizinhos)
print()


# ==================================================================
# 10. Treinando a árvore de decisão (sem padronizar)
# ==================================================================
print('===== 10. Treinando a árvore de decisão (sem padronizar) =====')
modelo_arvore = DecisionTreeClassifier(max_depth=4, random_state=42)
modelo_arvore.fit(atributos_treino, rotulos_treino)
print(modelo_arvore)
print("Profundidade:", modelo_arvore.get_depth(), "| Folhas:", modelo_arvore.get_n_leaves())
print("Previsões para os 8 primeiros do teste:", modelo_arvore.predict(atributos_teste.iloc[:8]).tolist())
print()


# ==================================================================
# 11. export_text: as perguntas que a árvore aprendeu
# ==================================================================
print('===== 11. export_text: as perguntas que a árvore aprendeu =====')
modelo_arvore_resumida = DecisionTreeClassifier(max_depth=2, random_state=42).fit(atributos_treino, rotulos_treino)
print(export_text(modelo_arvore_resumida, feature_names=colunas_preditoras))
print()


# ==================================================================
# 12. plot_tree: desenhando uma árvore de profundidade 3
# ==================================================================
print('===== 12. plot_tree: desenhando uma árvore de profundidade 3 =====')
modelo_arvore_desenho = DecisionTreeClassifier(max_depth=3, random_state=42).fit(atributos_treino, rotulos_treino)
figura, eixo = plt.subplots(figsize=(16, 7))
plot_tree(modelo_arvore_desenho, feature_names=colunas_preditoras, class_names=["normal", "baixa"],
          filled=True, rounded=True, impurity=True, fontsize=9, ax=eixo)
figura.tight_layout()
figura.savefig("figuras/a2_arvore_profundidade3.png", dpi=150)
plt.close(figura)
print("Figura salva em figuras/a2_arvore_profundidade3.png")
print()


# ==================================================================
# 13. feature_importances_: quais colunas a árvore mais usou
# ==================================================================
print('===== 13. feature_importances_: quais colunas a árvore mais usou =====')
importancias = pd.Series(modelo_arvore.feature_importances_, index=colunas_preditoras).sort_values(ascending=False)
print(importancias.round(3))
print()


# ==================================================================
# 14. Regressão: prever a potência a partir do clima
# ==================================================================
print('===== 14. Regressão: prever a potência a partir do clima =====')
colunas_clima = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                 "hora_decimal", "potencia_instalada_kwp"]
clima_treino, clima_teste, potencia_treino, potencia_teste = train_test_split(
    usina[colunas_clima], usina["potencia_ativa_kw"], test_size=0.25, random_state=42
)
print("Treino:", clima_treino.shape, "| Teste:", clima_teste.shape)
print("Sem stratify: o alvo é um número, não uma classe.")
print()


# ==================================================================
# 15. Treinando KNeighborsRegressor e DecisionTreeRegressor
# ==================================================================
print('===== 15. Treinando KNeighborsRegressor e DecisionTreeRegressor =====')
regressor_knn = make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=9)).fit(clima_treino, potencia_treino)
regressor_arvore = DecisionTreeRegressor(max_depth=8, random_state=42).fit(clima_treino, potencia_treino)
comparacao_regressao = pd.DataFrame({
    "inversor": usina.loc[clima_teste.index[:6], "inversor"],
    "irradiancia": clima_teste["irradiancia_poa_wm2"].iloc[:6],
    "real_kw": potencia_teste.iloc[:6],
    "knn_kw": regressor_knn.predict(clima_teste.iloc[:6]).round(2),
    "arvore_kw": regressor_arvore.predict(clima_teste.iloc[:6]).round(2),
})
print(comparacao_regressao)
print()


# ==================================================================
# 16. Usando o modelo: a curva esperada para amanhã
# ==================================================================
print('===== 16. Usando o modelo: a curva esperada para amanhã =====')
previsao_tempo = pd.read_csv("arquivos/previsao_tempo_2026-10-01.csv")
entrada_amanha = previsao_tempo.assign(potencia_instalada_kwp=118.8)[colunas_clima]
previsao_tempo["inv01_esperado_kw"] = regressor_arvore.predict(entrada_amanha).round(1)
energia_esperada_kwh = previsao_tempo["inv01_esperado_kw"].sum() * 0.25
print(previsao_tempo[["hora_decimal", "irradiancia_poa_wm2", "inv01_esperado_kw"]].iloc[::4].to_string(index=False))
print(f"Energia esperada do INV-01 no dia: {energia_esperada_kwh:.0f} kWh (cada intervalo = 0,25 h)")
print()
