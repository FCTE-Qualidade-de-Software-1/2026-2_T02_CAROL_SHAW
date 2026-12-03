# Calendário e Progresso do Projeto

## 1. Introdução

Esta página foi desenvolvida para acompanhar o desenvolvimento das entregas da equipe Carol Shaw ao longo do semestre. Seu papel central é monitorar se o escopo definido para cada ciclo de desenvolvimento está sendo entregue dentro do prazo estipulado e avaliar a cadência do avanço das atividades ao longo do tempo.



## 2. Métrica de Progresso (Taxa de Conclusão de Issues)

Para quantificar a evolução das atividades em cada milestone, adota-se a fórmula de porcentagem de conclusão de issues:

$$\text{Taxa de Conclusão } (\%) = \left( \frac{\text{Issues Concluídas}}{\text{Total de Issues}} \right) \times 100$$

**Definição dos Parâmetros:**

- **Issues Concluídas:** Quantidade de issues associadas à milestone que foram finalizadas, revisadas e fechadas após merge na branch principal (`main`).
- **Total de Issues:** Quantidade total de tarefas previstas e cadastradas para o escopo da respectiva milestone.

A métrica indica a completude do escopo acordado para a entrega, devendo ser confrontada com a distribuição temporal (gráfico de *burndown*) para verificar se a conclusão ocorreu de forma gradual e sustentável ou de forma abrupta.

## 3. Milestone: Entrega 1

<details class="note" markdown="1">
<summary>Entrega 1</summary>


### 3.1. Objetivo da Milestone

A milestone **Entrega 1** teve como objetivo consolidar as fundações analíticas e de documentação do projeto de avaliação do aplicativo **DF no Ponto**, englobando:

1. **Desenvolvimento da Fase 1 do Processo de Avaliação:** definição do propósito da avaliação, identificação dos requisitantes e partes interessadas, descrição detalhada do produto de software, justificativa das necessidades e seleção do modelo de qualidade baseado na ISO/IEC 25010.
2. **Desenvolvimento da Fase 2 do Processo de Avaliação:** planejamento da avaliação, desdobramento da abordagem GQM (*Goal Question Metric*) e definição dos critérios e métricas de julgamento técnico.
3. **Implantação da Plataforma de Documentação (GitPages):** estruturação inicial da GitPage da equipe com MkDocs Material para abrigar os artefatos do projeto.
4. **Primeira Versão do Artigo Científico:** redação inicial do artigo em LaTeX reportando a metodologia e as especificações de qualidade.
5. **Tabela de Contribuição da Equipe:** documentação do papel e da dedicação dos membros do grupo na fase inicial.

### 3.2. Dados Reais da Entrega 1

Os dados reais obtidos no repositório GitHub evidenciam a totalidade das issues cadastradas para a Entrega 1:

| Propriedade / Indicador | Dado Real da Milestone |
| :--- | :--- |
| **Nome da Milestone** | Entrega 1 |
| **Data de Abertura das Issues** | 31/10/2026 |
| **Data de Conclusão / Fechamento** | 04/11/2026 |
| **Total de Issues Cadastradas** | 5 |
| **Issues Concluídas** | 5 |
| **Taxa de Conclusão de Escopo** | **100%** |
| **Padrão de Fechamento** | Abertas e fechadas no mesmo dia, exceto a issue #7 que foi fechada apenas no dia 04/11, mas foi concluída no dia 31/10 |

#### Detalhamento das Issues da Entrega 1

| Nº Issue | Título da Tarefa | Abertura | Fechamento | Status |
| :---: | :--- | :---: | :---: | :---: |
| [#3](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/issues/3) | Definir requisitos da avaliação e modelo de qualidade (Fase 1) | 31/10/2026 | 31/10/2026 | Concluída |
| [#4](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/issues/4) | Especificação da Avaliação e Desdobramento GQM (Fase 2) | 31/10/2026 | 31/10/2026 | Concluída |
| [#5](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/issues/5) | Organização do relatório em LaTeX e criação da GitPage | 31/10/2026  | 31/10/2026  | Concluída |
| [#6](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/issues/6) | Análise de requisitos, metodologia e revisão técnica global | 31/10/2026  | 31/10/2026  | Concluída |
| [#7](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/issues/7) | Refinamentos e correções do artigo | 31/10/2026  | 04/11/2026  | Concluída |

**Cálculo da Taxa de Conclusão da Entrega 1:**

$$\text{Taxa de Conclusão (Entrega 1)} = \left( \frac{5}{5} \right) \times 100 = 100\%$$

### 3.3. Análise Crítica: Registro Retroativo e Prazos Maquiados

Devido à falta de planejamento do projeto e à falta de organização entre os membros da equipe, as issues referentes à Entrega 1 foram criadas e fechadas no mesmo dia apenas para seguir as regras do projeto. Esse procedimento incorreto resultou em dados retroativos e prazos maquiados: embora a taxa formal de conclusão aponte 100%, os tempos de ciclo ficaram artificialmente registrados na faixa de 20 a 30 minutos por atividade. Na realidade, o trabalho foi desenvolvido de maneira desordenada e desassistida ao longo de dias, sem qualquer rastreamento prévio no GitHub Projects. Esse registro tardio anulou a gestão visual no quadro Kanban, mascarou atrasos reais e impediu que a equipe e a professora acompanhassem o verdadeiro ritmo de avanço do projeto durante a Entrega 1.

### 3.4. Gráfico de Burndown da Entrega 1

O gráfico de *burndown* a seguir ilustra a anomalia gerada pelo registro retroativo na Entrega 1. Durante quase todo o ciclo (de 17/10 a 30/10), o quadro não registrava nenhuma issue. No dia 31/10, as 5 issues foram cadastradas e concluídas:

![Grafico Burndown da Entrega 1](imagens/Grafico.jpg)

*Gráfico de Burndown da Entrega 1 - 17/10/2026 a 04/11/2026 - Fonte Github Projects*



</details>





## 4. Ações de Correção para a Entrega 2 e Ciclo Corretivo

Para sanar em definitivo as falhas de rastreabilidade identificadas na Entrega 1, a equipe estabeleceu a seguinte diretriz de governança:

> **"A partir de agora, toda tarefa será criada como Issue e movida no Projects antes do código ser feito."**

As regras operacionais obrigatórias para a fase de correção e para a Entrega 2 são:

1. **Criação Prévia no Backlog:** Nenhuma atividade de documentação, correção ou codificação pode ser iniciada sem que uma Issue formal tenha sido previamente cadastrada no repositório, vinculada à Milestone correspondente e com *Assignees* definidos.
2. **Estimativa de Esforço Declarada:** Toda issue deve conter em seu corpo uma estimativa inicial em horas de trabalho (ex: `Horas Estimadas: 2`), possibilitando comparar tempo previsto com tempo real.
3. **Movimentação Obrigatória no Kanban:** O responsável pela tarefa deve obrigatoriamente movimentar o cartão no quadro [GitHub Projects ](https://github.com/orgs/FCTE-Qualidade-de-Software-1/projects/44):
   - De `To Do` para `In Progress` imediatamente antes de iniciar a execução;
   - De `In Progress` para `In Review` no momento da abertura do Pull Request;
   - De `In Review` para `Done` somente após a revisão por pares (*code review*) e a conclusão do *merge* na branch `main`.
4. **Isolamento em Branches (Git Flow):** Todo desenvolvimento ocorre em branch temática específica da issue (ex: `docs/gestao_calendario`), eliminando commits diretos desordenados.
5. **Fim do Registro Retroativo:** Fica estritamente vedada a criação de issues após a conclusão do trabalho, assegurando que o *burndown*, o *Lead Time* e o *Cycle Time* reflitam dados verídicos e auditáveis.

## 5. Milestone: Correção Entrega 1

<details class="note" markdown="1">
<summary>Correção Entrega 1</summary>

### 5.1. Objetivo da Milestone

A milestone **Correção Entrega 1** foi instituída para executar o plano de melhoria contínua e atender pontualmente aos feedbacks recebidos na avaliação inicial da disciplina, reestruturando com dados reais as seguintes áreas:

1. **Reestruturação e Implantação do Framework PSM-CID:** revisão estrutural e criação de páginas analíticas dedicadas na GitPage (Visão Geral, Calendário e Progresso, Recursos e Custos, Desempenho do Processo e Acompanhamento Geral).
2. **Revisão e Aprofundamento do GQM (Fase 2):** revisão completa da metodologia GQM, detalhando o embasamento teórico das métricas, escalas de pontuação, métodos de cálculo e questões norteadoras.
3. **Alinhamento entre as Fases 1 e 2:** reforço da coesão e rastreabilidade entre as fases de avaliação do produto, vinculando as necessidades dos requisitantes aos Objetivos de Desenvolvimento Sustentável (ODS).
4. **Verificação e Validação do Artigo Científico:** revisão integral do texto acadêmico em LaTeX, sanando inconsistências conceituais e ajustando citações científicas e referencial teórico.

### 5.2. Dados da Milestone "Correção Entrega 1"

A milestone de correção foi aberta no dia 7 de Novembro de 2026 e foi **concluída com 100% do escopo (21/21 issues fechadas)**, organizada em 4 frentes de trabalho estruturantes:

--8<-- "docs/gestao/metricas/correcao-entrega-1/resumo.md"

#### Detalhamento das Tarefas da Correção da Entrega 1

| Tarefa / Frente de Correção | Escopo Principal | Tempo Aprox. | Status |
| :--- | :--- | :---: | :---: |
| **Reestruturação da Gestão e Visão Geral (PSM-CID)** | Redefinição do framework PSM-CID, fluxo de trabalho e regras Kanban | ~12 horas | Concluído |
| **Revisão e reestruturação do GQM** | Revisar a metodologia utilizada, incluindo a explicação e o embasamento teórico das métricas, escalas, métodos de cálculo e questões adotadas, garantindo sua coerência e fundamentação. | ~10 horas | Concluído |
| **Alinhamento entre as Fases 1 e 2** | Verificar e aprimorar a coesão entre as duas fases, incluindo questões norteadoras que servirão de guia para a aplicação do GQM, bem como revisar a seleção e a utilização dos Objetivos de Desenvolvimento Sustentável (ODS). | ~2 horas | Concluído |
| **Verificação e validação do artigo** | Realizar uma revisão geral do artigo, identificando e corrigindo possíveis inconsistências conceituais, metodológicas e textuais, assegurando o alinhamento com os demais artefatos do projeto. | ~4 horas | Concluído |

**Cálculo da Taxa de Conclusão da Correção:**

--8<-- "docs/gestao/metricas/correcao-entrega-1/taxa_conclusao.md"

*Cálculo feito apenas sobre as issues abertas e fechadas até o momento*

### 5.3. Gráfico de Burndown da Correção da Entrega 1

Diferentemente da Entrega 1, o gráfico de *burndown* da fase de correção reflete uma taxa de consumo de escopo progressiva, à medida que os artefatos foram revisados, documentados e submetidos via Pull Request:


![Burndown da milestone Correção Entrega 1](metricas/correcao-entrega-1/burndown.png)

*Burndown da milestone Correção Entrega 1 — gerado a partir das Issues do GitHub*

</details>

## 6. Milestone: Entrega 2
<details class="note" markdown="1">
<summary>Entrega 2</summary>

### 6.1. Objetivo da Milestone

A milestone **Entrega 2** foi instituída para conectar as especificações de qualidade do projeto à sua aplicação prática, estruturando um plano reprodutível que permita coletar dados reais e convertê-los em julgamentos fundamentados sobre o produto de software, contemplando as seguintes frentes:

1. **Projeto e Documentação do Método de Avaliação (Fase 3)**: elaboração de um plano de avaliação autossuficiente e padronizado, definindo, documentando e fundamentando o método escolhido, acompanhado de instruções detalhadas que garantam sua execução completa e reprodutível por qualquer avaliador.

2. **Especificação de Recursos e Cronograma (Fase 3)**: levantamento e detalhamento de toda a infraestrutura necessária para a realização dos testes — incluindo ferramentas, ambientes de execução e massas de dados — aliados à estruturação do cronograma das atividades de avaliação.

3. **Coleta de Medidas e Análise Comparativa (Fase 4)**: execução prática dos procedimentos planejados na Fase 3 para obtenção das métricas reais do software, realizando o cruzamento e a análise dos dados coletados frente aos critérios e requisitos de qualidade previamente estabelecidos.

4. **Julgamento dos Resultados e Parecer Técnico (Fase 4)**: consolidação e interpretação das comparações realizadas em um parecer formal e documentado, traduzindo as evidências empíricas em um diagnóstico conclusivo sobre a qualidade do produto avaliado.

### 6.2. Dados da Milestone "Entrega 2"

A milestone foi aberta no dia 15 de Novembro de 2026, com o escopo de 4 frentes de trabalho estruturantes. Até 24/11/2026, **29 das 30 issues cadastradas foram concluídas (96,7%)**, restando apenas a issue de fechamento (#54) para revisão final e publicação da release:

--8<-- "docs/gestao/metricas/entrega-2/resumo.md"

#### Detalhamento das Tarefas da Entrega 2

| Tarefa / Frente de Trabalho | Escopo Principal | Tempo Aprox. | Status |
| :--- | :--- | :---: | :---: |
| **Projeto e Documentação do Método de Avaliação (Fase 3)** | Definir, fundamentar e documentar o método de avaliação escolhido, elaborando instruções detalhadas e autossuficientes para garantir que qualquer avaliador consiga reproduzir os testes completamente. | ~8 horas | Concluído |
| **Especificação de Recursos e Cronograma (Fase 3)** | Levantar e especificar toda a infraestrutura necessária para a execução (ferramentas, ambientes e massas de dados), além de estruturar o cronograma detalhado das ações de avaliação. | ~6 horas | Concluído |
| **Coleta de Medidas e Análise Comparativa (Fase 4)** | Executar os procedimentos planejados na Fase 3 para coletar as métricas reais do software e realizar a análise comparativa dos dados obtidos frente aos critérios e requisitos definidos. | ~10 horas | Concluído |
| **Julgamento dos Resultados, Artigo e Fechamento (Fase 4)** | Interpretar e consolidar os resultados em parecer técnico, atualizar o artigo LaTeX, revisar a consistência global e publicar a release da Entrega 2. | ~6 horas | Em revisão final |

**Cálculo da Taxa de Conclusão da Entrega 2:**

--8<-- "docs/gestao/metricas/entrega-2/taxa_conclusao.md"

*Cálculo feito apenas sobre as issues abertas e fechadas até o momento*

### 6.3. Gráfico de Burndown da Entrega 2

O gráfico de *burndown* abaixo acompanha o consumo progressivo das 30 issues da **Entrega 2** (29 concluídas até 24/11/2026 — **96,7%** de conclusão), evidenciando o cumprimento contínuo das entregas de coleta, análise, resultados, protótipos e artigo ao longo do ciclo, restando apenas o encerramento da issue #54 e a publicação da release:

![Burndown da milestone Entrega 2](metricas/entrega-2/burndown.png)

*Burndown da milestone Entrega 2 — gerado a partir das Issues do GitHub*

</details>

!!! info "Fonte dos dados"
    Os gráficos e tabelas desta página são gerados automaticamente pelo script [`scripts/gestao/gerar_metricas_gestao.py`](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/blob/main/scripts/gestao/gerar_metricas_gestao.py), que consulta as Issues do repositório pela API do GitHub e aplica as mesmas regras de cálculo descritas acima. O workflow [Métricas de Gestão](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/actions/workflows/metricas-gestao.yml) atualiza os arquivos a cada alteração nas Issues e diariamente. Os dados brutos usados ficam versionados em [`docs/gestao/metricas/dados/issues.json`](https://github.com/FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW/blob/main/docs/gestao/metricas/dados/issues.json).

## Histórico de Versões

| ID | Descrição | Autor | Data | Revisor | Data |
| :-: | :--- | :--- | :---: | :--- | :---: |
| 01 | Criação e estruturação da página de Calendário e Progresso | [João Guilherme Fonseca](https://github.com/JoaoGuilherme14) | 09/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 |
| 02 | Adição da tabela de desempenho da milestone e do gráfico de burndown | [Vitor Bessa](https://github.com/bessazs) | 11/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 |
| 03 | Revisão e correção do documento | [Pedro Ramos](https://github.com/PedroRSR) | 11/11/2026 | [Vitor Bessa](https://github.com/bessazs) | 24/11/2026 |
| 04 | Adição do conteúdo da Entrega 2 | [Vitor Bessa](https://github.com/bessazs) | 15/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 |
| 05 | Revisão textual, atualização dos status das milestones e correção dos iframes da Entrega 2 para `to=now` (#54) | [João Guilherme Capozzi](https://github.com/jonas3688) | 24/11/2026 | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 |
| 06 | Substituição da tabela de contribuição por histórico de versões | [Pedro Ramos](https://github.com/PedroRSR) | 24/11/2026 | [Vitor Bessa](https://github.com/bessazs) | 24/11/2026 |
| 07 | Substituição dos painéis do Grafana por gráficos e tabelas gerados a partir da API do GitHub | [Vitor Bessa](https://github.com/bessazs) | 03/12/2026 | - | - |
