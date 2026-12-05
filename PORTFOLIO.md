# Portfólio — Samuel Maia

[Site oficial do portfólio](https://www.samuelmaia-analytics.com.br/)

O portfólio reúne projetos pessoais que demonstram engenharia de dados voltada à confiabilidade da informação. Os repositórios descrevem o problema tratado, as decisões técnicas, as evidências disponíveis e os limites entre execução local, demonstração e arquitetura proposta.

## Projetos estratégicos

1. **[Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)** — Projeto principal do portfólio. Dados inconsistentes em relatórios executivos são difíceis de rastrear. Construí um pipeline local em Python, SQL, dbt e DuckDB com contratos, testes de qualidade, linhagem e uma decisão de publicação auditável. A decisão registrada permite compreender por que um dado pode seguir para consumo ou precisa ser retido. A [aplicação oficial](https://governed-analytics-platform.streamlit.app/) apresenta referências Azure e AWS. Na edição de origem, implementei promoção governada de releases com GitHub Apps, Rulesets, Actions, SHA-256, Ed25519 e revogação de credenciais temporárias. A última promoção foi confirmada no GitHub; o aceite funcional hospedado permanece pendente.
2. **[Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)** — Projeto estratégico de IA aplicada, com uma demonstração offline de RAG e uma integração com Azure AI Foundry validada em piloto privado. Validei em piloto privado o Azure AI Foundry (Microsoft Foundry), deployment GPT-4.1 Mini, Responses API e agentes versionados, com Microsoft Entra ID e Azure RBAC, sem autenticação por chaves locais. Os controles locais de FinOps incluem orçamento persistente, limites de tokens, idempotência, registro de consumo e fallback. A inferência externa permanece desabilitada na demonstração pública.
3. **[Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)** — Divergências entre ingestão e consumo dificultam confiar nos indicadores de pedidos e produtos. Implementei um Lakehouse local com PySpark, Delta Lake, schemas explícitos, reconciliação e controle de publicação. A execução documentada produziu seis datasets Silver e quatro tabelas Gold, com 186 testes automatizados. A implantação em nuvem não está comprovada.

## Projetos complementares

- **[Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes)** — Workflows dispersos dificultam identificar atrasos e prioridades. Desenvolvi uma central com Python, SQL, DuckDB e Streamlit, integrada ao Pipefy via GraphQL, que reúne SLA, backlog e alertas. A visão consolidada permite identificar demandas vencidas, sem responsável ou prioritárias; quando a integração não está configurada, a demonstração utiliza dados de exemplo.

Projetos adicionais em [todos os repositórios](https://github.com/samuelmaia-analytics?tab=repositories): AWS Serverless Access Counter, Churn Prediction e Revenue Intelligence.

As entregas são pessoais e não representam implantações ou resultados de clientes da Avanade. Resultados de testes são históricos, vinculados à execução e ao escopo documentados.
