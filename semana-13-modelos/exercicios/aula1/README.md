# Semana 13, Aula 1: exercícios

**Tema:** Escolhendo o modelo pelo propósito

Todos os exercícios usam os arquivos da pasta `arquivos/` do kit. Execute os scripts a partir da **raiz do kit**, por exemplo `python exercicios/aula1/solucoes/exercicio_01_explorando_a_usina.py`. Use nomes de variáveis explicativos (nada de `K`, `N`, `X`, `y`) e `random_state=42` nos valores fixos (a semente só muda dentro de laços de repetição).

Os exercícios 1 a 3 desta aula são individuais e rápidos. O último é um mini-projeto entregue por **Pull Request**, na branch `feature/escolha-do-modelo`.

## Exercício 1: Explorando a usina

**Enunciado.** Com `arquivos/usina_serra_azul_set2026.csv`, calcule: (1) a energia do mês de cada inversor (cada intervalo dura 15 minutos, ou seja, 0,25 h) e a produtividade em kWh/kWp; (2) o percentual de intervalos com baixa performance por hora cheia, só no INV-03; (3) o mesmo percentual por dia, só no INV-05.

**O que você deve observar.** Em energia absoluta o maior inversor parece o melhor, mas a produtividade coloca todos na mesma régua. O INV-03 tem um problema que depende do **horário**; o INV-05, um problema que começa em uma **data**. Cada padrão sugere colunas diferentes para o modelo.

**Dica.** `groupby(...).agg(nome=(coluna, função))` e `data_hora.dt.hour` / `dt.day`.

**Solução de referência:** `solucoes/exercicio_01_explorando_a_usina.py` · **Saída esperada:** `solucoes/saidas/exercicio_01_explorando_a_usina.txt`

---

## Exercício 2: Momentos parecidos

**Enunciado.** Use o histórico do INV-02 e as colunas `irradiancia_poa_wm2`, `temperatura_modulo_c` e `hora_decimal`. Para um momento novo (600 W/m², 30 °C no módulo, 9h), preveja a potência como a média dos K vizinhos mais próximos, com K = 3, 5 e 9, primeiro **sem** padronizar e depois **padronizando** as colunas.

**O que você deve observar.** Sem padronizar, os vizinhos têm irradiância quase igual, mas aparecem de manhã e de tarde: a hora quase não pesa. Padronizando, os vizinhos passam a ser do mesmo horário.

**Dica.** Padronizar = `(coluna - média) / desvio`. Use `Series.nsmallest(K)` para achar os vizinhos.

**Solução de referência:** `solucoes/exercicio_02_momentos_parecidos.py` · **Saída esperada:** `solucoes/saidas/exercicio_02_momentos_parecidos.txt`

---

## Exercício 3: Regras do analista

**Enunciado.** Partindo da função `classificar_por_regras` da aula, acrescente uma regra para a frequência da rede acima de 60,2 Hz. Compare as duas versões com o chute "sempre 0" em acerto, intervalos de baixa performance encontrados e alarmes falsos.

**O que você deve observar.** O chute "sempre 0" acerta 88% sem encontrar nenhuma falha. Cada regra a mais encontra mais intervalos de baixa performance. É isso que uma árvore de decisão faz, só que escolhendo os limites sozinha.

**Dica.** Use `usina.apply(funcao, axis=1)` para aplicar a função linha a linha.

**Solução de referência:** `solucoes/exercicio_03_regras_do_analista.py` · **Saída esperada:** `solucoes/saidas/exercicio_03_regras_do_analista.txt`

---

## Exercício 4: Melhor corte por coluna (Pull Request)

**Enunciado.** Para cada uma das 8 colunas preditoras, teste vários limites (percentis) e calcule o Gini ponderado do corte `coluna <= limite`. Monte um ranking. Depois, preencha `ficha_de_escolha.md` escolhendo o tipo de problema (regressão ou classificação) e o modelo (KNN ou árvore) para os 3 cenários abaixo, com uma frase de justificativa.

- **A.** O técnico de campo precisa de uma regra simples para conferir no celular quando o alerta chegar.
- **B.** Prever a potência esperada de um inversor comparando com momentos de clima parecido do histórico.
- **C.** As colunas têm escalas muito diferentes (W/m², V, Hz) e algumas leituras extremas que ainda não foram tratadas.

**O que você deve observar.** A tensão DC fica disparada no topo do ranking. Repare que o melhor limite de cada coluna depende dos percentis testados: o scikit-learn testa todos os valores possíveis, por isso o limite da aula é diferente.

**Dica.** `np.percentile(coluna, lista_de_percentis)` gera os candidatos. Exemplo de ficha em `solucoes/ficha_de_escolha_exemplo.md`.

**Solução de referência:** `solucoes/exercicio_04_melhor_corte_por_coluna.py` · **Saída esperada:** `solucoes/saidas/exercicio_04_melhor_corte_por_coluna.txt`

---

## Critérios de avaliação do Pull Request

- Branch `feature/escolha-do-modelo` criada a partir da `main`, com commits pequenos e mensagens claras.
- Nomes de variáveis explicativos e `random_state=42` nos valores fixos.
- Nenhuma coluna que carregue a própria geração entre as preditoras.
- Resultados comparados com o baseline.
- Arquivo `.md` com três frases (ou um parágrafo) interpretando os números.
- Descrição do Pull Request explicando o que foi feito.

```bash
git checkout main
git pull
git checkout -b feature/escolha-do-modelo
# ... resolva o exercício ...
git add .
git commit -m "feat: resolve exercicio 4 da semana 13"
git push -u origin feature/escolha-do-modelo
# abra o Pull Request no GitHub
```
