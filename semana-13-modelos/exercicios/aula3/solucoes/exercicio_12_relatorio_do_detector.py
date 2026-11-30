"""Exercício 12 (Pull Request): relatório de avaliação do detector de baixa performance."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.metrics import ConfusionMatrixDisplay, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

pd.set_option("display.width", 160)
pd.set_option("display.max_columns", 12)
usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                      "hora_decimal", "potencia_instalada_kwp", "tensao_dc_v", "frequencia_rede_hz"]
atributos_treino, atributos_teste, rotulos_treino, rotulos_teste = train_test_split(
    usina[colunas_preditoras], usina["baixa_performance"], test_size=0.25, random_state=42,
    stratify=usina["baixa_performance"])

candidatos = {"baseline": DummyClassifier(strategy="most_frequent"),
              "knn K=5": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
              "arvore max_depth=4": DecisionTreeClassifier(max_depth=4, random_state=42),
              "arvore max_depth=None": DecisionTreeClassifier(max_depth=None, random_state=42)}
linhas = []
for nome_modelo, modelo in candidatos.items():
    modelo.fit(atributos_treino, rotulos_treino)
    previsto = modelo.predict(atributos_teste)
    linhas.append({"modelo": nome_modelo,
                   "precisao_1": precision_score(rotulos_teste, previsto, zero_division=0),
                   "recall_1": recall_score(rotulos_teste, previsto),
                   "f1_treino": f1_score(rotulos_treino, modelo.predict(atributos_treino)),
                   "f1_teste": f1_score(rotulos_teste, previsto),
                   "alarmes_falsos": int(((previsto == 1) & (rotulos_teste.to_numpy() == 0)).sum()),
                   "falhas_perdidas": int(((previsto == 0) & (rotulos_teste.to_numpy() == 1)).sum())})
print(pd.DataFrame(linhas).set_index("modelo").round(3))

figura, eixos = plt.subplots(1, 2, figsize=(10, 4.4))
for eixo, nome_modelo in zip(eixos, ["knn K=5", "arvore max_depth=4"]):
    ConfusionMatrixDisplay.from_estimator(candidatos[nome_modelo], atributos_teste, rotulos_teste,
                                          display_labels=["normal (0)", "baixa (1)"], cmap="Blues",
                                          colorbar=False, ax=eixo)
    eixo.set_title(nome_modelo)
figura.tight_layout()
pasta_saida = "exercicios/aula3/solucoes/saidas"
os.makedirs(pasta_saida, exist_ok=True)
figura.savefig(f"{pasta_saida}/matrizes_detector.png", dpi=120)
print(f"\nFigura salva em {pasta_saida}/matrizes_detector.png")
