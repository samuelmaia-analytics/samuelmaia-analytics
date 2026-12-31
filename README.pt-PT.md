# Samuel Maia

**Data Engineer | Analytics Engineering at Avanade | Cloud & Lakehouse | Data Governance | Applied AI**

Trabalho em Engenharia de Dados na Avanade desde outubro de 2026, como Analyst, Data Engineering. Os projetos abaixo são pessoais e independentes da Avanade e dos seus clientes.

- **[Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public):** Uma análise só é fiável quando se conhece a origem, a qualidade e a autorização de utilização dos dados. O GAP verifica isso dentro do pipeline e regista uma decisão auditável antes do consumo, com contratos, testes, linhagem e Publication Gate. As páginas de receita, vendedores e retenção usam totais reais agregados da Olist, sem linhas individuais nem grupos com menos de 10 registros. Em 29 e 30/12/2026, quatro execuções locais do n8n demonstraram checagens de qualidade, interrupção por falha e separação de 50 linhas com defeitos na Quarantine.
- **[Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse):** Lakehouse em PySpark e Delta Lake, com quarentena, Publication Gate, linhagem e modelo dimensional. A base completa, com 33.819.106 ocorrências de produtos em pedidos, foi reconciliada localmente, sem perdas. O pipeline também rodou no Azure Databricks e no Databricks Free Edition, em execuções manuais com dados sintéticos. Em 30/12/2026, o CI aprovou 568 testes com dados sintéticos e 43 de navegador. O dashboard ganhou indicadores e notas mais legíveis, e os diagramas passaram a seguir evidências do código. As execuções em nuvem continuam manuais, sem agendamento.
- **[Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry):** Assistente RAG para governação de dados que cita as fontes e se abstém quando não há evidência. A demonstração pública funciona offline, com dados sintéticos. A integração com Azure AI Foundry foi validada num piloto privado, com Entra ID e RBAC.
- **[Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes):** Central analítica integrada no Pipefy por API GraphQL. Reúne SLA, backlog e alertas para mostrar pedidos vencidos ou sem responsável. Tem modo de demonstração.

No GAP, testes pontuais no Snowflake e no Microsoft Fabric reproduziram os totais aprovados em 30/12/2026. O pipeline continua local.

[Perfil completo](README.md) · [Portfólio](https://www.samuelmaia-analytics.com.br/) · [Currículo](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/)
