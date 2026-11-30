# Kit da Semana 13: Implementação de Modelo Básico

Curso **Machine Learning e Visão Computacional** (Turma T4), SENAI/SC TEC. Todos os dados são **fictícios**, criados para as aulas.

**Cenário.** A Usina Solar Serra Azul (fictícia) tem 6 inversores de 100 kW. O centro de monitoramento quer responder duas perguntas com Machine Learning: **quanto cada inversor deveria gerar** com o clima do momento (regressão) e **se um intervalo está com baixa performance** (classificação). Nesta semana escolhemos entre **KNN** e **árvore de decisão**, separamos treino e teste, treinamos e avaliamos.

Esta usina é diferente da usina do Projeto Avaliativo do módulo e os dados já vêm limpos e integrados: aqui o foco é o modelo. No projeto, a carga, a limpeza e a integração dos dados do SCADA ficam por sua conta.

## Conteúdo

| Pasta | O que tem |
|---|---|
| `arquivos/` | `usina_serra_azul_set2026.csv` (6204 intervalos de 15 min) e `previsao_tempo_2026-10-01.csv` (previsão do tempo para o dia seguinte) |
| `aulas/` | `aulaN.py` (código das aulas) e `aulaN_saida_esperada.txt` (saída real da execução) |
| `exercicios/` | Para cada aula, `README.md` com os 4 exercícios e `solucoes/` com a solução de referência e a saída esperada |
| `figuras/` | Gráficos gerados pelos scripts das aulas |

## Como executar

Rode sempre a partir da raiz do kit (a pasta que contém `arquivos/`):

```bash
pip install pandas numpy scikit-learn matplotlib
python aulas/aula1.py
python exercicios/aula1/solucoes/exercicio_01_explorando_a_usina.py
```

No Google Colab, envie a pasta do kit para o Drive, use `%cd` até a raiz do kit e rode `!python aulas/aula1.py`.

Versões usadas para gerar as saídas: pandas 3.0, NumPy 2, scikit-learn 1.9, Matplotlib 3. Em outras versões podem aparecer diferenças pequenas nos números.

## Dicionário de dados (`usina_serra_azul_set2026.csv`)

Uma linha por inversor a cada 15 minutos, só na janela diurna (irradiância no plano dos módulos de pelo menos 200 W/m²).

| Coluna | Descrição | Unidade |
|---|---|---|
| `data_hora` | Data e hora do intervalo | — |
| `inversor` | Identificador do inversor (INV-01 a INV-06) | — |
| `hora_decimal` | Hora + minuto ÷ 60 | h |
| `irradiancia_poa_wm2` | Irradiância no plano dos módulos, medida na estação | W/m² |
| `temperatura_ambiente_c` | Temperatura do ar | °C |
| `temperatura_modulo_c` | Temperatura na traseira de um módulo | °C |
| `vento_ms` | Velocidade do vento | m/s |
| `potencia_instalada_kwp` | Potência de módulos ligada ao inversor | kWp |
| `tensao_dc_v` | Tensão DC na entrada do inversor | V |
| `temperatura_interna_c` | Temperatura do ar dentro do inversor | °C |
| `isolamento_kohm` | Resistência de isolamento do arranjo | kΩ |
| `frequencia_rede_hz` | Frequência da rede elétrica | Hz |
| `potencia_ativa_kw` | Potência ativa entregue à rede (alvo da regressão) | kW |
| `pr_intervalo` | `potencia_ativa_kw ÷ (potencia_instalada_kwp × irradiancia_poa_wm2 ÷ 1000)` | 0 a 1 |
| `baixa_performance` | 1 se `pr_intervalo` < 0,70 (alvo da classificação) | 0 ou 1 |

**Atenção ao vazamento:** `potencia_ativa_kw` e `pr_intervalo` carregam a própria geração e **não podem** ser preditoras do detector de baixa performance.

## Entrega com Git e Pull Request

Cada aula termina com um exercício entregue por Pull Request:

| Aula | Branch |
|---|---|
| 1 | `feature/escolha-do-modelo` |
| 2 | `feature/treino-e-teste` |
| 3 | `feature/avaliacao-do-modelo` |
