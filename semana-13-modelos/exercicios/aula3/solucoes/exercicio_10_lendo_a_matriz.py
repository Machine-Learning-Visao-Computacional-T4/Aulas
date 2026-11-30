"""Exercício 10: lendo a matriz de confusão do KNN."""
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                      "hora_decimal", "potencia_instalada_kwp", "tensao_dc_v", "frequencia_rede_hz"]
atributos_treino, atributos_teste, rotulos_treino, rotulos_teste = train_test_split(
    usina[colunas_preditoras], usina["baixa_performance"], test_size=0.25, random_state=42,
    stratify=usina["baixa_performance"])

modelo_knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=9)).fit(atributos_treino, rotulos_treino)
previsoes = modelo_knn.predict(atributos_teste)
verdadeiro_negativo, falso_positivo, falso_negativo, verdadeiro_positivo = confusion_matrix(rotulos_teste, previsoes).ravel()
print(f"VN = {verdadeiro_negativo} | FP = {falso_positivo} | FN = {falso_negativo} | VP = {verdadeiro_positivo}")

precisao = verdadeiro_positivo / (verdadeiro_positivo + falso_positivo)
recall = verdadeiro_positivo / (verdadeiro_positivo + falso_negativo)
f1 = 2 * precisao * recall / (precisao + recall)
acuracia = (verdadeiro_positivo + verdadeiro_negativo) / len(rotulos_teste)
print(f"Precisão (à mão) = {precisao:.3f} | Recall (à mão) = {recall:.3f} | F1 (à mão) = {f1:.3f} | Acurácia = {acuracia:.3f}")
print()
print(classification_report(rotulos_teste, previsoes, target_names=["normal (0)", "baixa (1)"], digits=3))

falsos_negativos = usina.loc[atributos_teste.index[(rotulos_teste.to_numpy() == 1) & (previsoes == 0)]]
print("Falsos negativos por inversor:")
print(falsos_negativos["inversor"].value_counts().to_string())
print(f"PR médio desses intervalos: {falsos_negativos['pr_intervalo'].mean():.3f}")
