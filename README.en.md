# Samuel Maia

[Português](README.md) · **English**

**Data Engineering at Avanade · Lakehouse, data quality, data governance and applied AI**

I have worked at Avanade since October 2026, as Analyst, Data Engineering. In my personal projects, I look at how a pipeline can show where data came from, whether it passed its checks and why it was released or held back.

[Portfolio](https://www.samuelmaia-analytics.com.br/en.html) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Resume in PDF, in Portuguese](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf) · [Email](mailto:samuelmaia.carreira@gmail.com)

## Featured projects

These are individual projects, independent of Avanade and its clients.

### [Governed Analytics Platform (GAP)](https://github.com/samuelmaia-analytics/governed-analytics-platform-public/blob/main/README.en.md)

Inconsistent data can reach a report and nobody knows why. In the GAP, contracts, tests and lineage are part of the processing, and the Publication Gate blocks the data, releases it with a warning or releases it, and records why.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/assets/diagramas/gap-en-claro-celular.svg">
  <source media="(max-width: 640px)" srcset="docs/assets/diagramas/gap-en-celular.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/diagramas/gap-en-claro.svg">
  <img src="docs/assets/diagramas/gap-en.svg" alt="GAP flow in four parts: prepare the data, check it in the same run, decide by five criteria in order, and release or stop without publishing." width="840">
</picture>

- **Failures:** I added 50 defects on purpose to a file. The pipeline set the 50 rows aside in quarantine and processed the rest.
- **Cloud:** on December 30, 2026, I repeated the calculations in Snowflake and Microsoft Fabric with 99,441 real, public Olist orders. The totals matched those of the project.
- **Decision:** one failed check blocks, even with a high average score. The cost is stopping more often.
- **Limit:** it was one run on each platform. The pipeline runs locally, and Azure and AWS are reference architectures.

`Python` `SQL` `dbt` `DuckDB` `PostgreSQL` `Streamlit` · [Open the app](https://governed-analytics-platform.streamlit.app/)

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse/blob/main/README.en.md)

A join without a defined grain multiplies rows and distorts the analysis without raising an error. I split orders and items into separate facts and aggregated the items before the join.

- **Counts:** in the full public Instacart dataset, 33,819,106 product occurrences were reconciled with no lost or multiplied rows.
- **Decision:** a repeated item stops the run instead of being removed silently. The cost is investigating before publishing.
- **Limit:** the full dataset ran only locally. On Databricks, the runs were manual, with synthetic data.

`PySpark` `Delta Lake` `Databricks` `pytest` `Playwright`

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry/blob/main/README.en.md)

An AI answer without a source does not help someone who has to justify a data rule. This assistant cites the file, the lines and the hash of the passage it used, and declines to answer when the source does not support a reply.

- **Safety:** it only reads. It does not run SQL, write or publish.
- **Decision:** I used term search, which runs offline and can be verified. The cost is missing questions written in other words.
- **Limit:** the public demo uses 8 fictional documents and has no language model. Across 30 assessed questions, it found the right document in 16 of the 20 with an answer and abstained in 6 of the 10 without one. I tested the integration with Azure AI Foundry and Microsoft Entra ID in a private pilot.

`Python` `RAG` `TF-IDF` `MCP`

## Other projects

- [Automation and Operations Hub](https://github.com/samuelmaia-analytics/central-automacao-operacoes): SLA, backlog and alerts from Pipefy, through GraphQL.
- [Churn Prediction](https://github.com/samuelmaia-analytics/churn-prediction): customer prioritization and drift monitoring.
- [Revenue Intelligence](https://github.com/samuelmaia-analytics/revenue-intelligence-platform-suite): revenue and retention metrics with single definitions.
- [Serverless access counter on AWS](https://github.com/samuelmaia-analytics/aws-serverless-access-counter): AWS re/Start final project. I developed the design and the code; the solution was not deployed on AWS.

## Skills

| Where I practiced | Technologies and practices |
|---|---|
| Data, in projects | Python, SQL, PySpark, Delta Lake, dbt, DuckDB, PostgreSQL, dimensional modeling |
| Governance, in projects | Contracts, quality tests, lineage, reconciliation, quarantine, publication control |
| AI and machine learning, in projects | RAG, MCP, scikit-learn, XGBoost, MLflow |
| AI agent governance | Rules in AGENTS.md, permissions, agents with a defined scope, creating and auditing skills |
| Delivery and applications, in projects | GitHub Actions, pytest, Playwright, Docker, Gitleaks, Streamlit, FastAPI, GraphQL, n8n |
| Cloud | In one-off runs: Microsoft Fabric, Power BI and Snowflake with real public data; Azure Databricks and Azure AI Foundry with synthetic data. AWS in an architecture project, not deployed |

## Education

- **Completed:** postgraduate degrees in Data Science and in Innovation and Digital Transformation, Gran Centro Universitário, 2026; bachelor's degree in Business Administration, FAEL, 2024
- **In progress:** postgraduate studies in Artificial Intelligence and in Cloud Computing Architecture and Projects, Gran Cursos
- **Course:** AWS re/Start, Escola da Nuvem, 270 hours, 2026

Fortaleza, CE, Brazil
