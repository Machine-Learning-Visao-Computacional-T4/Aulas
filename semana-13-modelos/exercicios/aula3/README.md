# Semana 13, Aula 3: exercícios

**Tema:** Avaliação básica dos resultados

Todos os exercícios usam os arquivos da pasta `arquivos/` do kit. Execute os scripts a partir da **raiz do kit**, por exemplo `python exercicios/aula3/solucoes/exercicio_09_baseline_e_acuracia.py`. Use nomes de variáveis explicativos (nada de `K`, `N`, `X`, `y`) e `random_state=42` nos valores fixos (a semente só muda dentro de laços de repetição).

Os exercícios 1 a 3 desta aula são individuais e rápidos. O último é um mini-projeto entregue por **Pull Request**, na branch `feature/avaliacao-do-modelo`.

## Exercício 9: Baseline e acurácia

**Enunciado.** Compare dois chutes (`DummyClassifier` com `most_frequent` e com `stratified`, este com `random_state=42`) com uma árvore de profundidade 4, todos no mesmo teste, olhando acurácia e recall da classe 1.

**O que você deve observar.** O chute do mais frequente tem 88% de acurácia e recall zero: nunca alerta. Com classe rara, a acurácia sozinha não serve para escolher o detector.

**Dica.** `recall_score(real, previsto)` usa a classe 1 como positiva por padrão.

**Solução de referência:** `solucoes/exercicio_09_baseline_e_acuracia.py` · **Saída esperada:** `solucoes/saidas/exercicio_09_baseline_e_acuracia.txt`

---

## Exercício 10: Lendo a matriz

**Enunciado.** Monte a matriz de confusão do KNN (K = 9) e extraia VN, FP, FN e VP com `.ravel()`. Calcule à mão precisão, recall, F1 e acurácia e confira com o `classification_report`. Depois, veja em quais inversores estão os falsos negativos e qual o PR médio deles.

**O que você deve observar.** Os números à mão batem com o relatório. Os falsos negativos se espalham por todos os inversores e têm PR perto de 0,70: são os casos de fronteira, difíceis até para um especialista.

**Dica.** Recall olha a **linha** da classe real; precisão olha a **coluna** da classe prevista.

**Solução de referência:** `solucoes/exercicio_10_lendo_a_matriz.py` · **Saída esperada:** `solucoes/saidas/exercicio_10_lendo_a_matriz.txt`

---

## Exercício 11: Regressão: treino × teste

**Enunciado.** Para K em [1, 3, 9, 15] e `max_depth` em [3, 6, 10, None], calcule MAE, RMSE e R² no treino e no teste do modelo de geração. Acrescente a coluna `diferenca_mae` (teste menos treino) e escolha a configuração de melhor equilíbrio.

**O que você deve observar.** K = 1 e a árvore sem limite zeram o erro no treino e pioram no teste: decoraram. O menor erro no teste aparece em uma configuração intermediária, com diferença pequena entre treino e teste.

**Dica.** Monte uma lista de pares `(nome, modelo)` e percorra com um único laço.

**Solução de referência:** `solucoes/exercicio_11_regressao_treino_teste.py` · **Saída esperada:** `solucoes/saidas/exercicio_11_regressao_treino_teste.txt`

---

## Exercício 12: Relatório do detector (Pull Request)

**Enunciado.** Compare baseline, KNN (K = 5), árvore (`max_depth=4`) e árvore sem limite. Para cada um, mostre precisão e recall da classe 1, F1 no treino e no teste, alarmes falsos e falhas perdidas. Salve as matrizes de confusão do KNN e da árvore de profundidade 4 em uma figura e escreva `relatorio_detector.md` com a sua recomendação.

**O que você deve observar.** KNN e árvore rasa empatam no teste. A árvore sem limite tem F1 = 1,0 no treino e gera mais que o triplo de alarmes falsos no teste. Quando o desempenho empata, o **propósito** decide: quem precisa explicar o alerta?

**Dica.** `ConfusionMatrixDisplay.from_estimator(modelo, atributos_teste, rotulos_teste, ax=eixo)`. Exemplo em `solucoes/relatorio_detector_exemplo.md`.

**Solução de referência:** `solucoes/exercicio_12_relatorio_do_detector.py` · **Saída esperada:** `solucoes/saidas/exercicio_12_relatorio_do_detector.txt`

---

## Critérios de avaliação do Pull Request

- Branch `feature/avaliacao-do-modelo` criada a partir da `main`, com commits pequenos e mensagens claras.
- Nomes de variáveis explicativos e `random_state=42` nos valores fixos.
- Nenhuma coluna que carregue a própria geração entre as preditoras.
- Resultados comparados com o baseline.
- Arquivo `.md` com três frases (ou um parágrafo) interpretando os números.
- Descrição do Pull Request explicando o que foi feito.

```bash
git checkout main
git pull
git checkout -b feature/avaliacao-do-modelo
# ... resolva o exercício ...
git add .
git commit -m "feat: resolve exercicio 12 da semana 13"
git push -u origin feature/avaliacao-do-modelo
# abra o Pull Request no GitHub
```
