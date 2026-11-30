"""Exercício 5: o que o stratify faz com a proporção de baixa performance."""
import pandas as pd
from sklearn.model_selection import train_test_split

usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")
colunas_preditoras = ["irradiancia_poa_wm2", "temperatura_modulo_c", "hora_decimal", "tensao_dc_v", "frequencia_rede_hz"]
atributos = usina[colunas_preditoras]
rotulos = usina["baixa_performance"]
print(f"Baixa performance no dataset completo: {100 * rotulos.mean():.2f}%\n")

linhas_resultado = []
for repeticao in range(50):   # a semente muda só dentro do laço
    for usar_estrato in [False, True]:
        _, _, _, rotulos_teste = train_test_split(atributos, rotulos, test_size=0.2, random_state=repeticao,
                                                  stratify=rotulos if usar_estrato else None)
        linhas_resultado.append({"stratify": usar_estrato, "baixa_no_teste_pct": 100 * rotulos_teste.mean()})
resumo = pd.DataFrame(linhas_resultado).groupby("stratify")["baixa_no_teste_pct"].agg(["mean", "min", "max", "std"])
print("Percentual de baixa performance no teste, em 50 divisões diferentes:")
print(resumo.round(2))
