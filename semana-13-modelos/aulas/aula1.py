"""Semana 13 · Aula 1: Escolhendo o modelo pelo propósito (KNN ou árvore de decisão).

Dados fictícios: Usina Solar Serra Azul, 6 inversores, setembro de 2026, intervalos de 15 minutos.
Rode a partir da raiz do kit:  python aulas/aula1.py
"""
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

pd.set_option("display.width", 130)
pd.set_option("display.max_columns", 16)
CORES_INVERSORES = {"INV-01": "#257de0", "INV-03": "#f47230", "INV-05": "#00b894"}


# ==================================================================
# 1. Carregando os dados da Usina Serra Azul
# ==================================================================
print('===== 1. Carregando os dados da Usina Serra Azul =====')
usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv", parse_dates=["data_hora"])
print(usina.shape)
print(usina[["data_hora", "inversor", "irradiancia_poa_wm2", "temperatura_modulo_c",
             "potencia_ativa_kw", "pr_intervalo", "baixa_performance"]].head())
print()


# ==================================================================
# 2. Duas perguntas, dois tipos de alvo
# ==================================================================
print('===== 2. Duas perguntas, dois tipos de alvo =====')
print("Pergunta 1: quanto o inversor deveria gerar? -> alvo numérico (regressão)")
print(usina["potencia_ativa_kw"].describe().round(1))
print("\nPergunta 2: este intervalo está com baixa performance? -> alvo 0 ou 1 (classificação)")
print(usina["baixa_performance"].value_counts().rename("intervalos").to_frame()
      .assign(proporcao=usina["baixa_performance"].value_counts(normalize=True).round(3)))
print()


# ==================================================================
# 3. Um retrato de cada inversor
# ==================================================================
print('===== 3. Um retrato de cada inversor =====')
retrato_inversores = usina.groupby("inversor").agg(
    potencia_instalada_kwp=("potencia_instalada_kwp", "first"),
    potencia_media_kw=("potencia_ativa_kw", "mean"),
    pr_medio=("pr_intervalo", "mean"),
    baixa_performance_pct=("baixa_performance", "mean"),
)
retrato_inversores["baixa_performance_pct"] *= 100
print(retrato_inversores.round(2))
print()


# ==================================================================
# 4. Gráfico: o PR de três inversores em um dia de céu limpo
# ==================================================================
print('===== 4. Gráfico: o PR de três inversores em um dia de céu limpo =====')
dia_escolhido = usina[usina["data_hora"].dt.day == 26]
figura, eixo = plt.subplots(figsize=(9, 4.6))
for inversor, cor in CORES_INVERSORES.items():
    leituras = dia_escolhido[dia_escolhido["inversor"] == inversor]
    eixo.plot(leituras["hora_decimal"], leituras["pr_intervalo"], marker="o", markersize=4,
              linewidth=2, color=cor, label=inversor)
eixo.axhline(0.70, color="#555555", linestyle="--", linewidth=1)
eixo.text(7.3, 0.712, "limite de baixa performance (PR = 0,70)", fontsize=9, color="#555555")
eixo.set_xlabel("Hora do dia")
eixo.set_ylabel("PR do intervalo")
eixo.set_title("26/09: o mesmo sol, três comportamentos")
eixo.legend(frameon=False)
eixo.grid(alpha=0.25)
eixo.spines[["top", "right"]].set_visible(False)
figura.tight_layout()
figura.savefig("figuras/a1_pr_tres_inversores.png", dpi=150)
plt.close(figura)
print("Figura salva em figuras/a1_pr_tres_inversores.png")
print()


# ==================================================================
# 5. KNN na mão: procurando momentos parecidos no histórico do INV-01
# ==================================================================
print('===== 5. KNN na mão: procurando momentos parecidos no histórico do INV-01 =====')
colunas_clima = ["irradiancia_poa_wm2", "temperatura_modulo_c", "hora_decimal"]
historico_inv01 = usina[usina["inversor"] == "INV-01"].reset_index(drop=True)
momento_novo = pd.Series({"irradiancia_poa_wm2": 820.0, "temperatura_modulo_c": 42.0, "hora_decimal": 11.5})
diferencas = historico_inv01[colunas_clima] - momento_novo
historico_inv01["distancia"] = np.sqrt((diferencas ** 2).sum(axis=1))
vizinhos_mais_proximos = historico_inv01.nsmallest(5, "distancia")
print(vizinhos_mais_proximos[colunas_clima + ["potencia_ativa_kw", "distancia"]].round(2))
print(f"Previsão (média dos 5 vizinhos): {vizinhos_mais_proximos['potencia_ativa_kw'].mean():.1f} kW")
print()


# ==================================================================
# 6. Quem manda na distância? A coluna com a maior escala
# ==================================================================
print('===== 6. Quem manda na distância? A coluna com a maior escala =====')
escalas = historico_inv01[colunas_clima].agg(["min", "max", "std"]).T.round(1)
print(escalas)
print("Na distância sem padronizar, 1 hora de diferença pesa o mesmo que 1 W/m² de irradiância.")
print("Os 5 vizinhos acima têm irradiância quase igual, mas horários de 9h45 a 14h15.")
print()


# ==================================================================
# 7. Padronizando antes de medir a distância
# ==================================================================
print('===== 7. Padronizando antes de medir a distância =====')
medias_clima = historico_inv01[colunas_clima].mean()
desvios_clima = historico_inv01[colunas_clima].std()
historico_padronizado = (historico_inv01[colunas_clima] - medias_clima) / desvios_clima
momento_padronizado = (momento_novo - medias_clima) / desvios_clima
historico_inv01["distancia_padronizada"] = np.sqrt(((historico_padronizado - momento_padronizado) ** 2).sum(axis=1))
vizinhos_padronizados = historico_inv01.nsmallest(5, "distancia_padronizada")
print(vizinhos_padronizados[colunas_clima + ["potencia_ativa_kw", "distancia_padronizada"]].round(2))
print(f"Previsão (média dos 5 vizinhos): {vizinhos_padronizados['potencia_ativa_kw'].mean():.1f} kW")
print()


# ==================================================================
# 8. KNN na mão para classificar: os vizinhos votam
# ==================================================================
print('===== 8. KNN na mão para classificar: os vizinhos votam =====')
colunas_votacao = ["irradiancia_poa_wm2", "hora_decimal", "tensao_dc_v"]
leitura_suspeita = pd.Series({"irradiancia_poa_wm2": 700.0, "hora_decimal": 12.0, "tensao_dc_v": 1015.0})
medias_votacao = usina[colunas_votacao].mean()
desvios_votacao = usina[colunas_votacao].std()
distancias_votacao = np.sqrt((((usina[colunas_votacao] - medias_votacao) / desvios_votacao
                               - (leitura_suspeita - medias_votacao) / desvios_votacao) ** 2).sum(axis=1))
vizinhos_votacao = usina.loc[distancias_votacao.nsmallest(7).index]
print(vizinhos_votacao[["inversor"] + colunas_votacao + ["baixa_performance"]])
votos = Counter(vizinhos_votacao["baixa_performance"])
print("Votos:", dict(votos), "-> classe prevista:", votos.most_common(1)[0][0])
print()


# ==================================================================
# 9. Uma "árvore" escrita à mão pelo analista
# ==================================================================
print('===== 9. Uma "árvore" escrita à mão pelo analista =====')
def classificar_por_regras(leitura):
    if leitura["tensao_dc_v"] < 1080:
        return 1
    if leitura["inversor"] == "INV-03" and leitura["hora_decimal"] >= 15:
        return 1
    return 0

previsao_regras = usina.apply(classificar_por_regras, axis=1)
acerto_regras = (previsao_regras == usina["baixa_performance"]).mean()
acerto_sempre_zero = (usina["baixa_performance"] == 0).mean()
encontrados_regras = ((previsao_regras == 1) & (usina["baixa_performance"] == 1)).sum()
print(f"Regras do analista acertam: {acerto_regras:.1%}")
print(f"Chutar sempre 0 (tudo normal) acerta: {acerto_sempre_zero:.1%}")
print(f"Intervalos de baixa performance encontrados pelas regras: {encontrados_regras} de {usina['baixa_performance'].sum()}")
print()


# ==================================================================
# 10. Impureza de Gini: o quanto um grupo está misturado
# ==================================================================
print('===== 10. Impureza de Gini: o quanto um grupo está misturado =====')
def impureza_gini(rotulos_do_grupo):
    proporcoes = rotulos_do_grupo.value_counts(normalize=True)
    return 1 - (proporcoes ** 2).sum()

print(f"Gini de todos os intervalos: {impureza_gini(usina['baixa_performance']):.3f}")
print(f"Gini de um grupo só de zeros: {impureza_gini(pd.Series([0] * 10)):.3f}")
print(f"Gini de um grupo meio a meio: {impureza_gini(pd.Series([0, 1] * 5)):.3f}")
print()


# ==================================================================
# 11. Procurando o melhor corte em tensao_dc_v (o que a árvore faz)
# ==================================================================
print('===== 11. Procurando o melhor corte em tensao_dc_v (o que a árvore faz) =====')
def gini_do_corte(coluna, limite):
    lado_esquerdo = usina.loc[usina[coluna] <= limite, "baixa_performance"]
    lado_direito = usina.loc[usina[coluna] > limite, "baixa_performance"]
    peso_esquerdo = len(lado_esquerdo) / len(usina)
    return peso_esquerdo * impureza_gini(lado_esquerdo) + (1 - peso_esquerdo) * impureza_gini(lado_direito)

limites_candidatos = [1000, 1040, 1060, 1080, 1100, 1120]
resultado_cortes = pd.DataFrame({
    "limite": limites_candidatos,
    "gini_ponderado": [round(gini_do_corte("tensao_dc_v", limite), 4) for limite in limites_candidatos],
})
print(resultado_cortes)
melhor_linha = resultado_cortes.loc[resultado_cortes["gini_ponderado"].idxmin()]
print(f"Melhor pergunta: tensao_dc_v <= {melhor_linha['limite']:.0f}?")
print()


# ==================================================================
# 12. Primeiro contato com o scikit-learn (e uma armadilha)
# ==================================================================
print('===== 12. Primeiro contato com o scikit-learn (e uma armadilha) =====')
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_modulo_c", "hora_decimal", "tensao_dc_v", "frequencia_rede_hz"]
atributos = usina[colunas_preditoras]
rotulos = usina["baixa_performance"]
modelo_knn_um_vizinho = KNeighborsClassifier(n_neighbors=1).fit(atributos, rotulos)
modelo_arvore_livre = DecisionTreeClassifier(random_state=42).fit(atributos, rotulos)
print(f"KNN (K=1) acertando os intervalos que ele mesmo guardou: {modelo_knn_um_vizinho.score(atributos, rotulos):.1%}")
print(f"Árvore sem limite de profundidade, nos mesmos intervalos: {modelo_arvore_livre.score(atributos, rotulos):.1%}")
print()


# ==================================================================
# 13. Nenhum dos dois extrapola: um inversor maior que todos
# ==================================================================
print('===== 13. Nenhum dos dois extrapola: um inversor maior que todos =====')
from sklearn.neighbors import KNeighborsRegressor
from sklearn.tree import DecisionTreeRegressor

colunas_regressao = ["irradiancia_poa_wm2", "temperatura_modulo_c", "hora_decimal", "potencia_instalada_kwp"]
knn_regressor = KNeighborsRegressor(n_neighbors=5).fit(usina[colunas_regressao], usina["potencia_ativa_kw"])
arvore_regressora = DecisionTreeRegressor(max_depth=8, random_state=42).fit(usina[colunas_regressao], usina["potencia_ativa_kw"])
momentos_teste = pd.DataFrame({"irradiancia_poa_wm2": [800.0, 800.0], "temperatura_modulo_c": [40.0, 40.0],
                               "hora_decimal": [12.0, 12.0], "potencia_instalada_kwp": [129.6, 200.0]})
print(momentos_teste.assign(previsao_knn_kw=knn_regressor.predict(momentos_teste).round(1),
                            previsao_arvore_kw=arvore_regressora.predict(momentos_teste).round(1)))
print("Maior potência instalada no treino:", usina["potencia_instalada_kwp"].max(), "kWp")
print()
