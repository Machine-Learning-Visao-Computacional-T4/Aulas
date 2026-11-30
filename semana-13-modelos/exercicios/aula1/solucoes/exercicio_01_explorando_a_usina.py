"""Exercício 1: Explorando a usina antes de escolher o modelo."""
import pandas as pd

pd.set_option("display.width", 120)
usina = pd.read_csv("arquivos/usina_serra_azul_set2026.csv", parse_dates=["data_hora"])

# 1) Energia do mês por inversor (cada intervalo dura 15 min = 0,25 h) e produtividade (kWh/kWp)
resumo_inversores = usina.groupby("inversor").agg(potencia_instalada_kwp=("potencia_instalada_kwp", "first"),
                                                  energia_kwh=("potencia_ativa_kw", lambda potencia: potencia.sum() * 0.25))
resumo_inversores["produtividade_kwh_kwp"] = resumo_inversores["energia_kwh"] / resumo_inversores["potencia_instalada_kwp"]
print(resumo_inversores.round(1).sort_values("energia_kwh", ascending=False))

# 2) Percentual de baixa performance por hora cheia, só no INV-03
inv03 = usina[usina["inversor"] == "INV-03"]
baixa_por_hora = inv03.groupby(inv03["data_hora"].dt.hour)["baixa_performance"].mean().mul(100).round(1)
print("\nINV-03: % de intervalos com baixa performance por hora")
print(baixa_por_hora.to_string())

# 3) Percentual de baixa performance por dia, só no INV-05
inv05 = usina[usina["inversor"] == "INV-05"]
baixa_por_dia = inv05.groupby(inv05["data_hora"].dt.day)["baixa_performance"].mean().mul(100).round(0)
print("\nINV-05: % de intervalos com baixa performance por dia")
print(baixa_por_dia.to_string())
