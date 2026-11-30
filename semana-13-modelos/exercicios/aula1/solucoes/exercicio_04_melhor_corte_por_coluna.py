"""Exercício 4 (Pull Request): qual pergunta a árvore faria primeiro?"""
import numpy as np
import pandas as pd

usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_ambiente_c", "temperatura_modulo_c", "vento_ms",
                      "hora_decimal", "potencia_instalada_kwp", "tensao_dc_v", "frequencia_rede_hz"]

def impureza_gini(rotulos_do_grupo):
    proporcoes = rotulos_do_grupo.value_counts(normalize=True)
    return 1 - (proporcoes ** 2).sum()

def gini_do_corte(coluna, limite):
    lado_esquerdo = usina.loc[usina[coluna] <= limite, "baixa_performance"]
    lado_direito = usina.loc[usina[coluna] > limite, "baixa_performance"]
    if len(lado_esquerdo) == 0 or len(lado_direito) == 0:
        return impureza_gini(usina["baixa_performance"])
    peso_esquerdo = len(lado_esquerdo) / len(usina)
    return peso_esquerdo * impureza_gini(lado_esquerdo) + (1 - peso_esquerdo) * impureza_gini(lado_direito)

melhores_cortes = []
for coluna in colunas_preditoras:
    limites_candidatos = np.unique(np.percentile(usina[coluna], [1, 2, 3, 5] + list(range(10, 100, 5)) + [97, 98, 99]))
    ginis = [gini_do_corte(coluna, limite) for limite in limites_candidatos]
    posicao_melhor = int(np.argmin(ginis))
    melhores_cortes.append({"coluna": coluna, "melhor_limite": round(limites_candidatos[posicao_melhor], 2),
                            "gini_ponderado": round(ginis[posicao_melhor], 4)})

ranking = pd.DataFrame(melhores_cortes).sort_values("gini_ponderado").reset_index(drop=True)
print(f"Gini sem nenhuma pergunta: {impureza_gini(usina['baixa_performance']):.4f}")
print(ranking)
print(f"Primeira pergunta da árvore: {ranking.loc[0, 'coluna']} <= {ranking.loc[0, 'melhor_limite']}?")
