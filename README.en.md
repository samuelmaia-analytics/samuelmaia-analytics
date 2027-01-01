# Samuel Maia

[Português](README.md) · **English**

**Data Engineer | Analytics Engineering at Avanade | Cloud & Lakehouse | Data Governance | Applied AI**

I have worked in Data Engineering at Avanade since October 2026, as Analyst, Data Engineering. In the personal projects below, I look at how a pipeline can show where data came from, whether it passed its checks and why it was released or held back. The three featured projects are individual work, independent of Avanade and its clients.

[Portfolio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Resume in PDF, in Portuguese](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf) · [Email](mailto:samuelmaia.carreira@gmail.com)

## Featured projects

### [Governed Analytics Platform (GAP)](https://github.com/samuelmaia-analytics/governed-analytics-platform-public/blob/main/README.en.md)

When quality and privacy are checked outside the pipeline, inconsistent data can reach a report and nobody knows why. I built the GAP for data teams that need to explain that decision. Contracts, tests and lineage are part of the processing, and the Publication Gate records whether the data was approved, needs review or was blocked.

To see how it reacts to failures, I added 50 defects on purpose to an items file: the pipeline set the 50 rows aside in quarantine and processed the rest. Without the orders file, it stopped before starting.

On December 30, 2026, I loaded 99,441 real, public Olist orders into Snowflake and Microsoft Fabric, the latter on an Azure capacity, and repeated the calculations. The totals by month and region and by state matched those of the project, and in Fabric the Power BI measures matched too. It was one run on each platform: the everyday pipeline runs locally, and the full Azure and AWS deployments are reference architectures only.

`Python` `SQL` `dbt` `DuckDB` `PostgreSQL` `Streamlit` `FastAPI` `n8n`

[App](https://governed-analytics-platform.streamlit.app/) · [Snowflake test](https://governed-analytics-platform.streamlit.app/snowflake-explorer) · [Fabric test](https://governed-analytics-platform.streamlit.app/microsoft-fabric)

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse/blob/main/README.en.md)

A join without a defined grain multiplies rows and distorts the analysis without raising an error. In this PySpark and Delta Lake lakehouse, I split orders and items into separate facts and aggregated the items before the join. Only data approved by the Publication Gate reaches Silver.

In the local run with the public Instacart dataset, all 33,819,106 product occurrences in orders were reconciled with no lost or multiplied rows. On Azure Databricks and Databricks Free Edition, the pipeline ran manually, with synthetic data and no scheduling. On December 31, 2026, CI passed 568 tests with synthetic data and 43 browser tests.

`PySpark` `Delta Lake` `Databricks` `pytest` `Playwright`

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry/blob/main/README.en.md)

An AI answer without a source does not help someone who has to justify a data rule. This assistant cites the file, the lines and the hash of the passage it used, and declines to answer when the source does not support a reply. It only reads: it does not run SQL, write or publish.

The public demo runs offline, with a fictional contract. I tested the integration with Azure AI Foundry and Microsoft Entra ID in a private pilot, which is not part of the repository.

`Python` `RAG` `TF-IDF` `MCP`

## Other projects

- [Automation and Operations Hub](https://github.com/samuelmaia-analytics/central-automacao-operacoes): SLA, backlog and alerts from Pipefy through GraphQL, with a demo mode.
- [Churn Prediction](https://github.com/samuelmaia-analytics/churn-prediction): a retention model with customer prioritization and drift monitoring.
- [Serverless access counter on AWS](https://github.com/samuelmaia-analytics/aws-serverless-access-counter): AWS re/Start group project, in which I took part in the implementation.

## Skills

| Where I practiced | Technologies and practices |
|---|---|
| Projects: data engineering | Python, SQL, PySpark, Delta Lake, dbt, DuckDB, PostgreSQL, dimensional modeling |
| Projects: quality and governance | Data contracts, quality tests, lineage, reconciliation, quarantine, publication control |
| Projects: applications and automation | Streamlit, FastAPI, GraphQL, n8n, Prefect |
| Projects: testing and delivery | GitHub Actions, pytest, Playwright, Ruff, mypy, Docker, Gitleaks |
| Projects: AI and machine learning | RAG, MCP, scikit-learn, XGBoost, MLflow |
| AI agent governance | Rules in AGENTS.md, permissions, agents with a defined scope, creating and auditing skills |
| Cloud, with real public data | Microsoft Fabric, Power BI, DAX, Snowflake |
| Cloud, with synthetic data | Azure Databricks, Azure AI Foundry |
| Cloud, as group work | AWS |

## Education

- Postgraduate degrees in Data Science and in Innovation and Digital Transformation, Gran Centro Universitário, 2026
- Postgraduate studies in Artificial Intelligence and in Cloud Computing Architecture and Projects, Gran Cursos, in progress
- Bachelor's degree in Business Administration, FAEL, 2024
- AWS re/Start, Escola da Nuvem, 270 hours, 2026

**Fortaleza, CE, Brazil**
