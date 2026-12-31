# Samuel Maia

**Data Engineer | Analytics Engineering at Avanade | Cloud & Lakehouse | Data Governance | Applied AI**

Trabalho com Engenharia de Dados na Avanade desde outubro de 2026, como Analyst, Data Engineering. Nos projetos pessoais abaixo, independentes da Avanade e de seus clientes, trato de qualidade, rastreabilidade, publicação controlada e IA aplicada.

[Portfólio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Currículo em PDF](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf) · [E-mail](mailto:samuelmaia.carreira@gmail.com)

## Projetos

### [Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)

Uma análise só é confiável quando se sabe a origem, a qualidade e a autorização de uso dos dados. O GAP verifica isso dentro do pipeline e registra uma decisão auditável antes do consumo, com contratos, testes, linhagem e Publication Gate. As páginas de receita, vendedores e retenção usam totais reais agregados da Olist, sem linhas individuais nem grupos com menos de 10 registros. Em 29 e 30/12/2026, quatro execuções locais do n8n demonstraram checagens de qualidade, interrupção por falha e separação de 50 linhas com defeitos na Quarantine.

Em 30/12/2026, repeti o cálculo dos totais no Snowflake e no Microsoft Fabric, com 99.441 pedidos e 112.650 itens públicos da Olist. Os valores por mês e região e por estado ficaram iguais aos aprovados. Foram testes pontuais: o pipeline roda localmente, e Azure e AWS são arquiteturas de referência.

`Python` `SQL` `dbt` `DuckDB` `PostgreSQL` `Streamlit` `FastAPI`

[Aplicativo](https://governed-analytics-platform.streamlit.app/) · [Teste no Snowflake](https://governed-analytics-platform.streamlit.app/snowflake-explorer) · [Teste no Fabric](https://governed-analytics-platform.streamlit.app/microsoft-fabric)

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

Lakehouse em PySpark e Delta Lake, com quarentena, Publication Gate, linhagem e modelo dimensional. A base completa, com 33.819.106 ocorrências de produtos em pedidos, foi reconciliada localmente, sem perdas. O pipeline também rodou no Azure Databricks e no Databricks Free Edition, em execuções manuais com dados sintéticos. Em 30/12/2026, o CI aprovou 568 testes com dados sintéticos e 43 de navegador. O dashboard ganhou indicadores e notas mais legíveis, e os diagramas passaram a seguir evidências do código. As execuções em nuvem continuam manuais, sem agendamento.

`PySpark` `Delta Lake` `Databricks` `pytest` `Playwright`

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)

Assistente RAG para governança de dados que cita as fontes e se abstém quando não há evidência. A demonstração pública funciona offline, com dados sintéticos. A integração com Azure AI Foundry foi validada em um piloto privado, com Entra ID e RBAC.

`RAG` `TF-IDF` `MCP` `Azure AI Foundry`

### [Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes)

Central analítica integrada ao Pipefy por API GraphQL. Reúne SLA, backlog e alertas para mostrar demandas vencidas ou sem responsável. Tem modo de demonstração.

`Python` `DuckDB` `GraphQL` `Streamlit`

## Competências

| Área | Tecnologias |
|---|---|
| Engenharia de dados | Python, SQL, PySpark, Spark SQL, Delta Lake, dbt, DuckDB, PostgreSQL |
| Qualidade e governança | Data Contracts, Data Quality, linhagem, reconciliação, Quarantine, Publication Gate |
| Aplicações e BI | Streamlit, FastAPI, Power BI, DAX, n8n, Prefect |
| DevSecOps | Gestão de repositórios no GitHub (regras de branch, CODEOWNERS, revisão por PR), GitHub Actions, Gitleaks, pip-audit, Dependabot, commits assinados, Docker, pytest, Ruff, mypy |
| IA e machine learning | RAG, MCP, governança de agentes com AGENTS.md e skills, scikit-learn, XGBoost, MLflow |
| Laboratórios | Azure Databricks, Snowflake, Microsoft Fabric, Azure AI Foundry, AWS |

## Formação

- Pós-graduações em Ciência de Dados e em Inovação e Transformação Digital, Gran Centro Universitário, 2026
- Pós-graduações em Inteligência Artificial e em Arquitetura e Projetos de Cloud Computing, Gran Cursos, em andamento
- Bacharelado em Administração, FAEL, 2024
- AWS re/Start, Escola da Nuvem, 270 h, 2026

## English summary

I work in Data Engineering at Avanade (Analyst, Data Engineering). My independent projects cover data quality, lineage, controlled publication and applied AI: a governed analytics platform whose totals I reproduced in Snowflake and Microsoft Fabric in one-time tests, a PySpark and Delta Lake lakehouse also run on Azure Databricks with synthetic data, and a RAG assistant that cites its sources.

**Fortaleza, CE, Brasil**
