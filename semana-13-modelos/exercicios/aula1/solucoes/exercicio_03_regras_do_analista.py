"""Exercício 3: Melhorando as regras escritas à mão."""
import pandas as pd

usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv")

def regras_da_aula(leitura):
    if leitura["tensao_dc_v"] < 1080:
        return 1
    if leitura["inversor"] == "INV-03" and leitura["hora_decimal"] >= 15:
        return 1
    return 0

def regras_melhoradas(leitura):
    if leitura["tensao_dc_v"] < 1080:
        return 1
    if leitura["frequencia_rede_hz"] > 60.2:
        return 1
    if leitura["inversor"] == "INV-03" and leitura["hora_decimal"] >= 15:
        return 1
    return 0

rotulos = usina["baixa_performance"]
for nome_regra, previsao in [("sempre 0", pd.Series(0, index=usina.index)),
                             ("regras da aula", usina.apply(regras_da_aula, axis=1)),
                             ("regras melhoradas", usina.apply(regras_melhoradas, axis=1))]:
    acerto = (previsao == rotulos).mean()
    encontrados = ((previsao == 1) & (rotulos == 1)).sum()
    alarmes_falsos = ((previsao == 1) & (rotulos == 0)).sum()
    print(f"{nome_regra:<18} acerto = {acerto:.1%} | baixa performance encontrada = {encontrados} de {rotulos.sum()} "
          f"| alarmes falsos = {alarmes_falsos}")
