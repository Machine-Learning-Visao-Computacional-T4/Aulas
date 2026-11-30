"""Exercício 6: caçando colunas que vazam o alvo."""
import pandas as pd
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_permitidas = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                      "hora_decimal", "potencia_instalada_kwp", "tensao_dc_v", "frequencia_rede_hz"]
suspeitas = ["potencia_ativa_kw", "pr_intervalo", "temperatura_interna_c", "isolamento_kohm"]

def avaliar(colunas):
    atributos_treino, atributos_teste, rotulos_treino, rotulos_teste = train_test_split(
        usina[colunas], usina["baixa_performance"], test_size=0.25, random_state=42, stratify=usina["baixa_performance"])
    arvore = DecisionTreeClassifier(max_depth=8, random_state=42).fit(atributos_treino, rotulos_treino)
    return f1_score(rotulos_teste, arvore.predict(atributos_teste))

print(f"{'só colunas permitidas':<36} F1 no teste = {avaliar(colunas_permitidas):.3f}")
for coluna in suspeitas:
    print(f"{'+ ' + coluna:<36} F1 no teste = {avaliar(colunas_permitidas + [coluna]):.3f}")

# a potência sozinha "não parece" vazar, mas basta uma conta para virar o próprio PR
usina["potencia_por_kwp_e_sol"] = usina["potencia_ativa_kw"] / (usina["potencia_instalada_kwp"] * usina["irradiancia_poa_wm2"] / 1000)
print(f"{'+ potencia / (kWp x irradiancia)':<36} F1 no teste = {avaliar(colunas_permitidas + ['potencia_por_kwp_e_sol']):.3f}")
