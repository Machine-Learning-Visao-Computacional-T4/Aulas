# Ficha de escolha do modelo (exemplo de resposta)

| Cenário | Tipo de problema | Modelo | Por quê |
|---|---|---|---|
| A. O técnico de campo precisa de uma regra simples para conferir no celular quando o alerta chegar | Classificação | Árvore de decisão | As perguntas sim/não viram regras legíveis (`export_text`), e o técnico entende por que o alerta foi gerado. |
| B. Prever a potência esperada de um inversor comparando com momentos de clima parecido do histórico | Regressão | KNN | O próprio modelo é uma busca por momentos parecidos; os vizinhos servem de justificativa. |
| C. As colunas têm escalas muito diferentes (W/m², V, Hz) e algumas leituras extremas que ainda não foram tratadas | Classificação | Árvore de decisão | A árvore compara cada coluna com um limite: a escala não muda a decisão e valores extremos pesam pouco. O KNN exigiria padronizar e sofreria com os extremos nas distâncias. |

**Primeira pergunta da árvore no exercício 4:** a coluna com menor Gini ponderado (veja a saída do script). Ela separa melhor os intervalos normais dos de baixa performance logo no primeiro corte.
