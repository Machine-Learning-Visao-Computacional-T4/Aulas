# Relatório de avaliação: detector de baixa performance (exemplo de resposta)

**Dados:** 6204 intervalos de 15 minutos (fictícios) da Usina Serra Azul, 75% para treino e 25% para teste, com `stratify` e `random_state=42`. Colunas que carregam a própria geração (`potencia_ativa_kw`, `pr_intervalo`) ficaram fora.

**Resultado:** o baseline acerta 88% sem detectar nenhuma falha, por isso a comparação é feita pelo recall, pela precisão e pelo F1 da classe 1. O KNN (K = 5) e a árvore (profundidade 4) ficam praticamente empatados no teste. A árvore sem limite de profundidade tem F1 de 1,0 no treino e cai no teste: decorou o treino.

**Recomendação:** colocar em uso a árvore de profundidade 4. O desempenho é igual ao do KNN, e ela explica cada alerta com poucas regras (tensão DC baixa, sobrefrequência da rede, horário no INV-03) que o técnico de campo consegue conferir.

**Cuidados:** os falsos negativos se espalham por todos os inversores e ficam perto do limite de PR 0,70, em dias de nuvens; uma única divisão treino/teste pode ter sorte ou azar, então vale confirmar com validação cruzada.
