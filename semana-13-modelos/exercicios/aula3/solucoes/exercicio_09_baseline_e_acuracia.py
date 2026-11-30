"""Exercício 9: a acurácia engana quando a classe 1 é rara."""
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                      "hora_decimal", "potencia_instalada_kwp", "tensao_dc_v", "frequencia_rede_hz"]
atributos_treino, atributos_teste, rotulos_treino, rotulos_teste = train_test_split(
    usina[colunas_preditoras], usina["baixa_performance"], test_size=0.25, random_state=42,
    stratify=usina["baixa_performance"])

candidatos = {
    "chute: mais frequente": DummyClassifier(strategy="most_frequent"),
    "chute: sorteio proporcional": DummyClassifier(strategy="stratified", random_state=42),
    "árvore (max_depth=4)": DecisionTreeClassifier(max_depth=4, random_state=42),
}
for nome_modelo, modelo in candidatos.items():
    previsoes = modelo.fit(atributos_treino, rotulos_treino).predict(atributos_teste)
    print(f"{nome_modelo:<28} acurácia = {accuracy_score(rotulos_teste, previsoes):.3f} | "
          f"recall da classe 1 = {recall_score(rotulos_teste, previsoes):.3f}")
