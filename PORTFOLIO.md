# Portfólio — Samuel Maia

[Site oficial do portfólio](https://www.samuelmaia-analytics.com.br/)

O portfólio reúne projetos pessoais que demonstram engenharia de dados voltada à confiabilidade da informação. Os repositórios descrevem o problema tratado, as decisões técnicas, as evidências disponíveis e os limites entre execução local, demonstração e arquitetura proposta.

## Três projetos principais

1. **[Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)** — Dados inconsistentes em relatórios executivos são difíceis de rastrear. Construí um pipeline local em Python, SQL, dbt e DuckDB com contratos, testes de qualidade, linhagem e uma decisão de publicação auditável. A decisão registrada permite compreender por que um dado pode seguir para consumo ou precisa ser retido. A [aplicação oficial](https://governed-analytics-platform.streamlit.app/) apresenta referências Azure e AWS, confirmadas visualmente, separando o fluxo local implementado das propostas em nuvem. A exibição dos diagramas autorizados verifica integridade SHA-256 e revogação. A plataforma inclui API FastAPI e RAG de governança. Os cinco checks públicos passaram em 28/11/2026; o Publication Gate de dados permanece em Needs Review.
2. **[Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)** — Divergências entre ingestão e consumo dificultam confiar nos indicadores de pedidos e produtos. Implementei um Lakehouse local com PySpark, Delta Lake, schemas explícitos, reconciliação e controle de publicação. A execução documentada produziu seis datasets Silver e quatro tabelas Gold, com 186 testes automatizados. A implantação em nuvem não está comprovada.
3. **[Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes)** — Workflows dispersos dificultam identificar atrasos e prioridades. Desenvolvi uma central com Python, SQL, DuckDB e Streamlit, integrada ao Pipefy via GraphQL, que reúne SLA, backlog e alertas. A visão consolidada permite identificar demandas vencidas, sem responsável ou prioritárias; quando a integração não está configurada, a demonstração utiliza dados de exemplo.

Projetos adicionais em [todos os repositórios](https://github.com/samuelmaia-analytics?tab=repositories): AWS Serverless Access Counter, Churn Prediction e Revenue Intelligence.

As entregas são pessoais e não representam implantações ou resultados de clientes da Avanade. Resultados de testes são históricos, vinculados à execução e ao escopo documentados.
