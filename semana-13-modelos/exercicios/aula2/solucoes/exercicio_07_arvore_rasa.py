"""Exercício 7: uma árvore rasa e legível."""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                      "hora_decimal", "potencia_instalada_kwp", "tensao_dc_v", "frequencia_rede_hz"]
atributos_treino, atributos_teste, rotulos_treino, rotulos_teste = train_test_split(
    usina[colunas_preditoras], usina["baixa_performance"], test_size=0.25, random_state=42,
    stratify=usina["baixa_performance"])

arvore_rasa = DecisionTreeClassifier(max_depth=3, min_samples_leaf=20, random_state=42).fit(atributos_treino, rotulos_treino)
print(export_text(arvore_rasa, feature_names=colunas_preditoras, show_weights=True))
print("Folhas:", arvore_rasa.get_n_leaves())
print("\nImportância das colunas:")
print(pd.Series(arvore_rasa.feature_importances_, index=colunas_preditoras).sort_values(ascending=False).round(3))
