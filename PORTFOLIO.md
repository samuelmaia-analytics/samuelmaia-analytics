# Portfólio — Samuel Maia

**Engenheiro de Dados | Python, SQL, PySpark, dbt e Azure | Lakehouse, Governança e Qualidade de Dados | Cloud, CI/CD e DevSecOps | Azure AI Foundry e IA Aplicada**

[Site oficial do portfólio](https://www.samuelmaia-analytics.com.br/)

O portfólio reúne projetos pessoais que demonstram engenharia de dados voltada à confiabilidade da informação. Os repositórios descrevem o problema tratado, as decisões técnicas, as evidências disponíveis e os limites entre execução local, demonstração e arquitetura proposta.

## Projetos estratégicos

1. **[Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)** — Dados inconsistentes ou sem autorização podem comprometer decisões analíticas. Desenvolvi o GAP com Python, SQL, dbt, DuckDB, Streamlit e FastAPI, integrando contratos, qualidade, linhagem, privacidade e Publication Gate. A plataforma registra decisões auditáveis antes do consumo. Na edição de origem, implementei promoção governada de releases com GitHub Actions, GitHub Apps, Rulesets, Gitleaks, SHA-256, Ed25519 e revogação de credenciais temporárias. A promoção mais recente foi confirmada no GitHub, com aceite hospedado pendente. O Gate de dados permanece em `Needs Review`; as arquiteturas Azure e AWS são referências de evolução. [Demonstração](https://governed-analytics-platform.streamlit.app/).
2. **[Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)** — Para reduzir respostas de IA sem evidência e preservar o controle de acesso e consumo, desenvolvi RAG com TF-IDF, citações verificáveis, abstenção e MCP autenticado de leitura em loopback. Validei um piloto privado com Azure AI Foundry (Microsoft Foundry), GPT-4.1 Mini, Responses API, agentes versionados, Microsoft Entra ID e Azure RBAC, sem chaves locais. A demonstração pública recupera evidências sintéticas offline, sem inferência externa; o piloto confirmou a integração autenticada. Orçamento persistente, limites de tokens, idempotência e fallback foram validados localmente, sem transferir decisões do Publication Gate à IA.
3. **[Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)** — Para evitar distorções entre ingestão e consumo, implementei um Lakehouse com Python, PySpark, Delta Lake, camadas Raw/Bronze/Silver/Gold/Quarantine, schemas explícitos e Publication Gate. A execução local validou seis datasets Silver, quatro tabelas Gold e 33.819.106 ocorrências de produtos em pedidos, sem perdas ou multiplicações nas reconciliações Gold documentadas. Foram 186 testes aprovados na validação histórica e 192 testes sintéticos na revisão posterior de governança, sem reexecutar os dados reais. Azure Databricks é a plataforma-alvo; a implantação em nuvem não foi comprovada.

## Projetos complementares

- **[Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes)** — Workflows dispersos dificultam identificar atrasos e prioridades. Desenvolvi uma central com Python, SQL, DuckDB e Streamlit, integrada ao Pipefy via GraphQL, que reúne SLA, backlog e alertas. A visão consolidada permite identificar demandas vencidas, sem responsável ou prioritárias; quando a integração não está configurada, a demonstração utiliza dados de exemplo.

Projetos adicionais em [todos os repositórios](https://github.com/samuelmaia-analytics?tab=repositories): AWS Serverless Access Counter, Churn Prediction e Revenue Intelligence.

As entregas são pessoais e não representam implantações ou resultados de clientes da Avanade. Resultados de testes são históricos, vinculados à execução e ao escopo documentados.
