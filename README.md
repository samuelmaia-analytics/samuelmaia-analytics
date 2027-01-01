# Samuel Maia

**Data Engineer | Analytics Engineering at Avanade | Cloud & Lakehouse | Data Governance | Applied AI**

Trabalho com Engenharia de Dados na Avanade desde outubro de 2026, como Analyst, Data Engineering. Nos projetos pessoais abaixo, investigo como um pipeline pode mostrar de onde veio um dado, se ele passou nas verificações e por que foi liberado ou retido. Desenvolvi os três destaques sozinho, com apoio de IA. Eles são independentes da Avanade e de seus clientes.

[Portfólio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Currículo em PDF](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf) · [E-mail](mailto:samuelmaia.carreira@gmail.com)

## Projetos em destaque

### [Governed Analytics Platform (GAP)](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)

Quando qualidade e privacidade são conferidas fora do pipeline, um dado inconsistente pode chegar ao relatório sem que ninguém saiba por quê. Construí o GAP para equipes de dados que precisam explicar essa decisão. Contratos, testes e linhagem fazem parte do processamento, e o Publication Gate registra se o dado foi aprovado, precisa de revisão ou foi bloqueado.

Para ver como ele reage a falhas, incluí 50 defeitos de propósito em um arquivo de itens: o pipeline separou as 50 linhas na quarentena e processou o restante. Sem o arquivo de pedidos, parou antes de começar.

Em 30/12/2026, carreguei 99.441 pedidos reais e públicos da Olist no Snowflake e no Microsoft Fabric, este em uma capacidade do Azure, e refiz os cálculos. Os totais por mês e região e por estado ficaram iguais aos do projeto, e no Fabric as medidas do Power BI também bateram. Foi uma execução em cada plataforma: o pipeline do dia a dia roda localmente, e a implantação completa em Azure e AWS aparece só como arquitetura de referência.

`Python` `SQL` `dbt` `DuckDB` `PostgreSQL` `Streamlit` `FastAPI` `n8n`

[Aplicativo](https://governed-analytics-platform.streamlit.app/) · [Teste no Snowflake](https://governed-analytics-platform.streamlit.app/snowflake-explorer) · [Teste no Fabric](https://governed-analytics-platform.streamlit.app/microsoft-fabric)

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

Um join sem granularidade definida multiplica linhas e distorce a análise sem gerar erro. Neste Lakehouse em PySpark e Delta Lake, separei pedidos e itens em fatos distintos e agreguei os itens antes do join. Só dados aprovados pelo Publication Gate chegam à Silver.

Na execução local com a base pública do Instacart, as 33.819.106 ocorrências de produtos em pedidos foram reconciliadas sem perdas nem multiplicações. No Azure Databricks e no Databricks Free Edition, o pipeline rodou manualmente, com dados sintéticos e sem agendamento. Em 31/12/2026, o CI aprovou 568 testes com dados sintéticos e 43 de navegador.

`PySpark` `Delta Lake` `Databricks` `pytest` `Playwright`

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)

Uma resposta de IA sem fonte não ajuda quem precisa justificar uma regra de dados. Este assistente cita o arquivo, as linhas e o hash do trecho usado e se abstém quando a base não sustenta a resposta. Ele só consulta: não executa SQL, não grava e não publica.

A demonstração pública roda offline, com um contrato fictício. Testei a integração com Azure AI Foundry e Microsoft Entra ID em um piloto privado, que não faz parte do repositório.

`Python` `RAG` `TF-IDF` `MCP`

## Outros projetos

- [Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes): SLA, backlog e alertas a partir do Pipefy, via GraphQL, com modo de demonstração.
- [Churn Prediction](https://github.com/samuelmaia-analytics/churn-prediction): modelo de retenção com priorização de clientes e monitoramento de drift.
- [Contador de acessos na AWS](https://github.com/samuelmaia-analytics/aws-serverless-access-counter): trabalho em grupo do AWS re/Start, com participação minha na implementação.

## Competências

| Onde pratiquei | Tecnologias e práticas |
|---|---|
| Projetos: engenharia de dados | Python, SQL, PySpark, Delta Lake, dbt, DuckDB, PostgreSQL, modelagem dimensional |
| Projetos: qualidade e governança | Contratos de dados, testes de qualidade, linhagem, reconciliação, quarentena, controle de publicação |
| Projetos: aplicações e automação | Streamlit, FastAPI, GraphQL, n8n, Prefect |
| Projetos: testes e entrega | GitHub Actions, pytest, Playwright, Ruff, mypy, Docker, Gitleaks |
| Projetos: IA e machine learning | RAG, MCP, scikit-learn, XGBoost, MLflow |
| Governança de agentes de IA | Regras em AGENTS.md, permissões, agentes com escopo definido, criação e auditoria de skills |
| Nuvem, com dados públicos reais | Microsoft Fabric, Power BI, DAX, Snowflake |
| Nuvem, com dados sintéticos | Azure Databricks, Azure AI Foundry |
| Nuvem, em trabalho de grupo | AWS |

## Formação

- Pós-graduações em Ciência de Dados e em Inovação e Transformação Digital, Gran Centro Universitário, 2026
- Pós-graduações em Inteligência Artificial e em Arquitetura e Projetos de Cloud Computing, Gran Cursos, em andamento
- Bacharelado em Administração, FAEL, 2024
- AWS re/Start, Escola da Nuvem, 270 h, 2026

## English summary

I work in Data Engineering at Avanade (Analyst, Data Engineering). My personal projects, independent of Avanade and its clients, look at how a pipeline can show where data came from, whether it passed its checks and why it was released or held back. They include a governed analytics platform whose totals I reproduced in Snowflake and Microsoft Fabric in one-time tests, a PySpark and Delta Lake lakehouse also run manually on Azure Databricks with synthetic data, and a RAG assistant that cites its sources or declines to answer.

**Fortaleza, CE, Brasil**
