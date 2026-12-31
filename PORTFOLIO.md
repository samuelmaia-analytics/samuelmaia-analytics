# Portfólio de Samuel Maia

[Site do portfólio](https://www.samuelmaia-analytics.com.br/) · [Perfil](README.md)

Projetos pessoais, independentes da Avanade e de seus clientes. Os resultados valem para a execução e a data indicadas em cada repositório.

1. **[Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public):** Uma análise só é confiável quando se sabe a origem, a qualidade e a autorização de uso dos dados. O GAP verifica isso dentro do pipeline e registra uma decisão auditável antes do consumo, com contratos, testes, linhagem e Publication Gate. Em 30/12/2026, repeti o cálculo dos totais no Snowflake e no Microsoft Fabric, com 99.441 pedidos e 112.650 itens públicos da Olist. Os valores por mês e região e por estado ficaram iguais aos aprovados. Foram testes pontuais: o pipeline roda localmente, e Azure e AWS são arquiteturas de referência. [Aplicativo](https://governed-analytics-platform.streamlit.app/).
2. **[Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse):** Lakehouse em PySpark e Delta Lake, com quarentena, Publication Gate, linhagem e modelo dimensional. A base completa, com 33.819.106 ocorrências de produtos em pedidos, foi reconciliada localmente, sem perdas. O pipeline também rodou no Azure Databricks e no Databricks Free Edition, em execuções manuais com dados sintéticos.
3. **[Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry):** Assistente RAG para governança de dados que cita as fontes e se abstém quando não há evidência. A demonstração pública funciona offline, com dados sintéticos. A integração com Azure AI Foundry foi validada em um piloto privado, com Entra ID e RBAC.
4. **[Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes):** Central analítica integrada ao Pipefy por API GraphQL. Reúne SLA, backlog e alertas para mostrar demandas vencidas ou sem responsável. Tem modo de demonstração.

Também disponíveis: [contador de acessos serverless na AWS](https://github.com/samuelmaia-analytics/aws-serverless-access-counter), feito em grupo no AWS re/Start, [Churn Prediction](https://github.com/samuelmaia-analytics/churn-prediction) e [Revenue Intelligence](https://github.com/samuelmaia-analytics/revenue-intelligence-platform-suite).
