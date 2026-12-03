# Gestão de Recursos e Custos (PSM)

## 1. Introdução

No âmbito do framework PSM-CID (Practical Software and Systems Measurement, McGarry et al., 2001), a categoria de informação Recursos e Custos desempenha um papel central na governança e sustentabilidade do projeto. Essa dimensão é responsável por monitorar de forma contínua o alocamento e o consumo de esforço humano (mensurado em horas de trabalho), traduzindo esse investimento operacional em termos econômicos e financeiros equivalentes.

Em projetos de engenharia de software, o tempo da equipe representa o recurso mais crítico e valioso. A medição sistemática do esforço — confrontando as horas inicialmente planejadas com as horas efetivamente realizadas em cada tarefa — permite avaliar a acurácia das estimativas da equipe, identificar precocemente sobrecargas ou ociosidades e manter o projeto dentro das margens operacionais esperadas.

Além disso, ao associar as horas trabalhadas a um valor de referência por hora profissional, o framework fornece visibilidade sobre o valor econômico gerado, transformando a dinâmica de execução em métricas quantitativas de custo que fundamentam decisões gerenciais e refinam a capacidade produtiva do grupo ao longo das iterações.

Para a equipe **Carol Shaw**, essa medição cumpre três funções centrais:

1. **Controle Financeiro Didático:** Avaliar a viabilidade e a valoração hipotética das horas investidas.
2. **Acompanhamento de Desvios:** Identificar discrepâncias entre a capacidade de trabalho estimada e a execução real.
3. **Equilíbrio Operacional:** Evitar a sobrecarga de integrantes e dar transparência às contribuições individuais no repositório.

---

## 2. Estrutura das Métricas e Fórmulas

Para garantir que o acompanhamento seja preciso e com completa clareza matemática, a modelagem reescreve a especificação dos cálculos de esforço e custo do projeto em expressões diretas:

### 2.1. Esforço Total Estimado (`Ee`)
Representa o somatório de todas as horas previstas nas Issues associadas a um Milestone no momento do planejamento inicial:

> `Esforço Estimado (Ee) = ∑ (Horas Estimadas por Issue)`

### 2.2. Esforço Total Realizado (`Et`)
Quantifica a soma das horas efetivamente dedicadas pela equipe para a conclusão das tarefas do Milestone:

> `Esforço Realizado (Et) = ∑ (Horas Reais Trabalhadas por Issue)`

### 2.3. Taxa de Variação de Esforço (`Ve`)
Mede o desvio percentual entre o tempo planejado e o tempo executado. É aplicada apenas a tarefas concluídas:

> `Variação do Esforço (%) = ((Esforço Realizado - Esforço Estimado) / Esforço Estimado) * 100`

*Nota: Se o esforço estimado for igual a 0, a variação é classificada como **Não Aplicável (N/A)**.*

### 2.4. Custo Financeiro Equivalente (`Custo`)
Calcula a valoração econômica do projeto tomando como base uma taxa didática de referência de **R$ 50,00 / hora**:

> `Custo Financeiro Equivalente = Esforço Realizado (Et) * R$ 50,00`

---

## 3. Matriz do Modelo de Informação (PSM)

A tabela abaixo sintetiza como a categoria de Recursos e Custos é operacionalizada no projeto:

| Dimensão PSM | Definição no Projeto Carol Shaw |
| :--- | :--- |
| **Necessidade de Informação** | O investimento em horas e o valor financeiro equivalente do Milestone estão aderentes ao planejamento inicial? |
| **Conceito Mensurável** | Volume de esforço de pessoal (em horas) e equivalência econômica por ciclo de entrega (*Milestone*). |
| **Entidade Auditada** | Issues cadastradas no repositório GitHub (`2026-2_T02_CAROL_SHAW`), considerando tempo previsto e tempo investido. |
| **Métricas Básicas** | • `He`: Esforço estimado (horas/issue)<br>• `Hr`: Esforço realizado (horas/issue ou membro)<br>• `Vh`: Valor hora de referência (R$ 50,00/h) |
| **Métricas Derivadas** | Esforço Total Estimado (`Ee`), Esforço Total Realizado (`Et`), Variação Percentual (`Ve`) e Custo Equivalente (`Custo`). |
| **Painel de Exibição** | Tabela comparativa por tarefa/Milestone com apuração de desvio e valor total no repositório. |

---

## 4. Regras de Decisão e Limiares de Acompanhamento

A equipe estabeleceu faixas de controle para classificar os desvios de esforço e orientar tomadas de decisão imediatas:

- **Faixa Verde (Adequado - até 10% de variação):** O planejamento foi preciso. O ritmo de trabalho da equipe está alinhado com a capacidade produtiva.
- **Faixa Amarela (Atenção - entre 10% e 20%):** Desvio moderado. A equipe realiza acompanhamento no Kanban para entender se houve subestimativa de complexidade.
- **Faixa Vermelha (Alerta de Revisão - acima de 20%):** Desvio crítico. Exige revisão imediata do escopo, redistribuição de tarefas e reavaliação das estimativas para os próximos Milestones.

---

## 5. Diretrizes Metodológicas da Equipe

1. **Adesão ao Plano de Ação:** A partir da Entrega 2, nenhuma tarefa é executada sem a definição prévia da estimativa de esforço (`Horas Estimadas: x`) na abertura da Issue no GitHub.
2. **Auditoria por Dados Reais:** A apuração individual não se baseia em estimativas teóricas fixas (ex: 16,6%), mas sim nos dados de commits, deleções, adições e registros de horas reais vinculados às Issues.
3. **Escopo de Cálculo:** A variação de esforço é computada apenas sobre Issues com status `Done` (concluídas e mescladas na branch `main`), evitando distorções provocadas por tarefas ainda em andamento.
4. **Caráter Didático:** O valor de R$ 50,00/h é um parâmetro simulado para fins de aprendizagem acadêmica sobre governança e custos de projetos de software, não configurando transação financeira real.

---

## 6. Entrega 1

Durante a **Entrega 1**, a equipe enfrentou limitações de governança e organização que impediram a aplicação estrita do rigor metodológico necessário para a coleta precisa de métricas de esforço. Como os registros operacionais no repositório ocorreram de forma retroativa (com as *Issues* sendo cadastradas e encerradas no mesmo dia apenas para cumprir os rituais formais da entrega), não houve o acompanhamento em tempo real nem o planejamento prévio do tempo exigido para cada atividade.

Essa ausência de estimativas iniciais registradas e o preenchimento tardio das tarefas inviabilizaram a aferição individual e coletiva das horas efetivamente dedicadas por cada membro ao longo do desenvolvimento. Como consequência, o cálculo da variação de esforço e a apuração do custo financeiro equivalente para esse ciclo inicial restaram prejudicados, mascarando a real distribuição de trabalho e a capacidade produtiva da equipe. 

Para corrigir essa deficiência, os dados da Entrega 1 serviram como diagnóstico para a reestruturação do fluxo de trabalho, estabelecendo que, a partir da fase de correção e para as entregas subsequentes, nenhuma tarefa seja iniciada sem a prévia atribuição de estimativa de horas e acompanhamento contínuo no quadro Kanban.

---

## 7. Correção da Entrega 1

Seguindo o fluxo de trabalho reestruturado, o acompanhamento da Milestone de Correção utiliza os dados extraídos diretamente das *Issues* e do quadro no GitHub Projects.

### 7.1. Apuração de Esforço por Issue

--8<-- "docs/gestao/metricas/correcao-entrega-1/esforco_issue.md"

### 7.2. Consolidação dos Dados da Milestone

![Esforço estimado vs realizado — Correção Entrega 1](metricas/correcao-entrega-1/estimado_vs_real.png)

![Horas trabalhadas por membro — Correção Entrega 1](metricas/correcao-entrega-1/horas_membro.png)

- **Esforço Estimado do Escopo Concluído (20 issues com `He` e `Hr` declarados, de 21 fechadas):** 41,00h *(total estimado das 21 issues: 43,00h)*
- **Esforço Realizado Acumulado:** 36,50h
- **Variação Global do Esforço:** -10,98%
- **Custo Financeiro Equivalente Acumulado:** R$ 1.825,00

*Nota metodológica: na Milestone de Correção da Entrega 1 (21/21 issues concluídas), a issue #20 não teve o campo `Horas Reais` preenchido no encerramento; o cálculo de variação (`Ve`) considera exclusivamente as 20 issues com ambos os campos (`He` e `Hr`) registrados.*


## 8. Entrega 2

Seguindo o fluxo de trabalho reestruturado, o acompanhamento da Milestone Entrega 2 utiliza os dados extraídos diretamente das *Issues* e do quadro no GitHub Projects.

### 8.1. Apuração de Esforço por Issue

--8<-- "docs/gestao/metricas/entrega-2/esforco_issue.md"

### 8.2. Consolidação dos Dados da Milestone

![Esforço estimado vs realizado — Entrega 2](metricas/entrega-2/estimado_vs_real.png)

![Horas trabalhadas por membro — Entrega 2](metricas/entrega-2/horas_membro.png)

- **Esforço Estimado do Escopo Concluído (24 issues com `He` e `Hr` declarados, de 29 fechadas):** 79,00h *(total estimado das 29 issues fechadas: 91,00h)*
- **Esforço Realizado Acumulado:** 56,60h
- **Variação Global do Esforço:** -28,35%
- **Custo Financeiro Equivalente Acumulado:** R$ 2.830,00

*Nota metodológica (posição de 24/11/2026): das 30 issues da Milestone Entrega 2, 29 estão concluídas e 1 segue aberta (#54 — Revisão Final e Release). Cinco issues encerradas (#45, #47, #51, #72 e #81) não tiveram `Horas Reais` declaradas e foram excluídas do cálculo de `Ve` para evitar distorção, sendo a tabela acima regenerada automaticamente a partir das Issues do GitHub.*


## 9. Avaliação dos Critérios de Decisão

Com base nas variações consolidadas até 24/11/2026 — **-10,98% (Faixa Amarela)** na Correção da Entrega 1 e **-28,35% (Faixa Vermelha por superestimativa conservadora)** na Entrega 2, ambas indicando entregas concluídas abaixo do teto de horas originalmente estimado — aplicam-se os seguintes limiares:

- **Abaixo ou igual a 10%:** Acurácia adequada nas estimativas da equipe. O planejamento inicial reflete a capacidade real de execução.
- **Entre 10,1% e 20%:** Faixa de atenção. A equipe acompanha o desvio para entender os motivos da divergência e avaliar ajustes nas próximas milestones.
- **Acima de 20%:** Alerta para revisão imediata das estimativas e readequação do planejamento do projeto.

## 10. Contribuição Individual da Equipe

Os percentuais abaixo são **estimativas**, obtidas pela combinação ponderada de três indicadores extraídos do repositório até 24/11/2026:

- **Horas reais** declaradas nas issues (peso de 50%);
- **Commits** (peso de 25%); e
- **Linhas** adicionadas e removidas em arquivos de texto autorais (peso de 25%).

| Integrante | Horas | Horas (%) | Commits (%) | Linhas (%) | **Final (%)** |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Cristiano Borges de Morais | 22,8 | 16,8 | 6,6 | 14,3 | **13,6** |
| João Guilherme Capozzi Gonçalves | 21,0 | 15,5 | 33,5 | 25,8 | **22,6** |
| João Guilherme Lima Veras Fonseca | 16,5 | 12,1 | 9,3 | 19,2 | **13,2** |
| Pedro Ramos Sousa Reis | 32,3 | 23,8 | 30,2 | 15,2 | **23,2** |
| Rodrigo Braz Ferreira Gontijo | 14,0 | 10,3 | 12,1 | 4,0 | **9,2** |
| Vitor Pereira Bessa | 29,3 | 21,6 | 8,2 | 21,5 | **18,2** |
| **Total** | **135,9** | **100,0** | **100,0** | **100,0** | **100,0** |

!!! info "Fonte dos dados"
    Os gráficos e tabelas desta página são gerados automaticamente pelo script [`scripts/gestao/gerar_metricas_gestao.py`](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/blob/main/scripts/gestao/gerar_metricas_gestao.py), que consulta as Issues do repositório pela API do GitHub e aplica as mesmas regras de cálculo descritas acima. O workflow [Métricas de Gestão](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/actions/workflows/metricas-gestao.yml) atualiza os arquivos a cada alteração nas Issues e diariamente. Os dados brutos usados ficam versionados em [`docs/gestao/metricas/dados/issues.json`](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/blob/main/docs/gestao/metricas/dados/issues.json).

## Histórico de Versões

| ID | Descrição | Autor | Data | Revisor | Data |
| :-: | :--- | :--- | :---: | :--- | :---: |
| 01 | Criação da página de recursos e custos | [Cristiano Morais](https://github.com/CristianoMoraiss) | 10/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 11/11/2026 |
| 02 | Inclusão dos gráficos de horas por membro e por milestone e da tabela de esforço por issue | [Vitor Bessa](https://github.com/bessazs) | 11/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 11/11/2026 |
| 03 | Adição do conteúdo da Entrega 2 | [Vitor Bessa](https://github.com/bessazs) | 15/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 |
| 04 | Saneamento dos dados consolidados da Correção da Entrega 1 (#37) | [João Guilherme Capozzi](https://github.com/jonas3688) | 22/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 |
| 05 | Apuração final de esforço e custos das milestones Correção E1 e Entrega 2 (#54) | [João Guilherme Capozzi](https://github.com/jonas3688) | 24/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 |
| 06 | Substituição da tabela de contribuição por histórico de versões e adição de contribuição individual da equipe | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 | [Vitor Bessa](https://github.com/bessazs) | 24/11/2026 |
| 07 | Substituição dos painéis do Grafana por gráficos e tabelas gerados a partir da API do GitHub | [Vitor Bessa](https://github.com/bessazs) | 03/12/2026 | - | - |
