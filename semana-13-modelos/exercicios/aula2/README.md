# Semana 13, Aula 2: exercícios

**Tema:** Separação treino/teste e treinamento

Todos os exercícios usam os arquivos da pasta `arquivos/` do kit. Execute os scripts a partir da **raiz do kit**, por exemplo `python exercicios/aula2/solucoes/exercicio_05_stratify_em_50_divisoes.py`. Use nomes de variáveis explicativos (nada de `K`, `N`, `X`, `y`) e `random_state=42` nos valores fixos (a semente só muda dentro de laços de repetição).

Os exercícios 1 a 3 desta aula são individuais e rápidos. O último é um mini-projeto entregue por **Pull Request**, na branch `feature/treino-e-teste`.

## Exercício 5: Stratify em 50 divisões

**Enunciado.** Separe 20% dos intervalos para teste 50 vezes, trocando a semente **dentro do laço** (`random_state=repeticao`), com e sem `stratify`. Resuma média, mínimo, máximo e desvio padrão do percentual de baixa performance no teste.

**O que você deve observar.** Sem `stratify`, o percentual no teste varia de uma divisão para outra; com `stratify`, fica sempre igual ao do dataset. Com uma classe rara, essa variação muda as métricas.

**Dica.** Use `stratify=rotulos if usar_estrato else None` para alternar.

**Solução de referência:** `solucoes/exercicio_05_stratify_em_50_divisoes.py` · **Saída esperada:** `solucoes/saidas/exercicio_05_stratify_em_50_divisoes.txt`

---

## Exercício 6: Caçando vazamento

**Enunciado.** Treine uma árvore (`max_depth=8`) só com as colunas permitidas e meça o F1 da classe 1 no teste. Depois acrescente, uma de cada vez, as colunas suspeitas `potencia_ativa_kw`, `pr_intervalo`, `temperatura_interna_c` e `isolamento_kohm`. Por fim, crie a coluna `potencia / (kWp × irradiância / 1000)` e teste também.

**O que você deve observar.** `pr_intervalo` dá F1 = 1,0: o alvo é calculado a partir dela. A potência sozinha parece inofensiva, mas uma conta simples a transforma no próprio PR. Vazamento se decide pelo **jeito como a coluna é calculada**, não só pelo número que ela produz.

**Dica.** Escreva uma função `avaliar(colunas)` que faz o split, treina e devolve o F1.

**Solução de referência:** `solucoes/exercicio_06_cacando_vazamento.py` · **Saída esperada:** `solucoes/saidas/exercicio_06_cacando_vazamento.txt`

---

## Exercício 7: Árvore rasa

**Enunciado.** Treine uma `DecisionTreeClassifier(max_depth=3, min_samples_leaf=20, random_state=42)` e imprima as regras com `export_text(..., show_weights=True)`, o número de folhas e as importâncias.

**O que você deve observar.** `show_weights=True` mostra quantos intervalos de cada classe caíram em cada folha. Repare na folha de `potencia_instalada_kwp <= 116,10`: só um inversor tem essa potência. A árvore usou a coluna como um "nome" do INV-03.

**Dica.** Compare com a árvore de profundidade 3 da aula, que não tinha `min_samples_leaf`.

**Solução de referência:** `solucoes/exercicio_07_arvore_rasa.py` · **Saída esperada:** `solucoes/saidas/exercicio_07_arvore_rasa.txt`

---

## Exercício 8: Geração esperada para amanhã (Pull Request)

**Enunciado.** Treine um `KNeighborsRegressor` (K = 9, padronizado) e um `DecisionTreeRegressor` (`max_depth=8`) para prever `potencia_ativa_kw` a partir do clima, da hora e da potência instalada. Use `arquivos/previsao_tempo_2026-10-01.csv` para calcular a energia esperada de **cada inversor** em 01/10/2026 com os dois modelos. Salve em CSV e escreva em `geracao.md` três frases comparando os modelos.

**O que você deve observar.** Os dois modelos dão valores próximos, e a energia esperada cresce com a potência instalada. Pense: o INV-05 vai mesmo gerar o que o modelo espera?

**Dica.** Energia (kWh) = soma das potências previstas × 0,25 h. Use `DataFrame.assign(potencia_instalada_kwp=...)` para montar a entrada.

**Solução de referência:** `solucoes/exercicio_08_geracao_esperada.py` · **Saída esperada:** `solucoes/saidas/exercicio_08_geracao_esperada.txt`

---

## Critérios de avaliação do Pull Request

- Branch `feature/treino-e-teste` criada a partir da `main`, com commits pequenos e mensagens claras.
- Nomes de variáveis explicativos e `random_state=42` nos valores fixos.
- Nenhuma coluna que carregue a própria geração entre as preditoras.
- Resultados comparados com o baseline.
- Arquivo `.md` com três frases (ou um parágrafo) interpretando os números.
- Descrição do Pull Request explicando o que foi feito.

```bash
git checkout main
git pull
git checkout -b feature/treino-e-teste
# ... resolva o exercício ...
git add .
git commit -m "feat: resolve exercicio 8 da semana 13"
git push -u origin feature/treino-e-teste
# abra o Pull Request no GitHub
```
