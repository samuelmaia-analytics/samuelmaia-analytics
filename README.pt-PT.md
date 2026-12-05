# Samuel Maia — Engenharia de Dados

**Engenheiro de Dados | Python, SQL, PySpark, dbt e Azure | Lakehouse, Governação e Qualidade de Dados | Cloud, CI/CD e DevSecOps | Azure AI Foundry e IA Aplicada**

Atuo com Engenharia de Dados na Avanade (Analyst, Data Engineering), com foco em plataformas confiáveis, seguras e rastreáveis, da ingestão à publicação. Nos projetos pessoais, transformo problemas de qualidade, governação e IA em soluções com evidências verificáveis.

Sou graduado em Administração, pós-graduado em Ciência de Dados e em Inovação e Transformação Digital. Curso duas pós-graduações lato sensu na Gran Cursos, em Inteligência Artificial e Arquitetura e Projetos de Cloud Computing.

## Projetos pessoais

- [Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public): Dados inconsistentes ou sem autorização podem comprometer decisões analíticas. Desenvolvi o GAP com Python, SQL, dbt, DuckDB, Streamlit e FastAPI, integrando contratos, qualidade, linhagem, privacidade e Publication Gate. A plataforma registra decisões auditáveis antes do consumo. Na edição de origem, implementei promoção governada de releases com GitHub Actions, GitHub Apps, Rulesets, Gitleaks, SHA-256, Ed25519 e revogação de credenciais temporárias. A promoção mais recente foi confirmada no GitHub, com aceite hospedado pendente. O Gate de dados permanece em `Needs Review`; as arquiteturas Azure e AWS são referências de evolução.
- [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry): Para reduzir respostas de IA sem evidência e preservar o controlo de acesso e consumo, desenvolvi RAG com TF-IDF, citações verificáveis, abstenção e MCP autenticado de leitura em loopback. Validei um piloto privado com Azure AI Foundry (Microsoft Foundry), GPT-4.1 Mini, Responses API, agentes versionados, Microsoft Entra ID e Azure RBAC, sem chaves locais. A demonstração pública recupera evidências sintéticas offline, sem inferência externa; o piloto confirmou a integração autenticada. Orçamento persistente, limites de tokens, idempotência e fallback foram validados localmente, sem transferir decisões do Publication Gate à IA.
- [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse): Para evitar distorções entre ingestão e consumo, implementei um Lakehouse com Python, PySpark, Delta Lake, camadas Raw/Bronze/Silver/Gold/Quarantine, schemas explícitos e Publication Gate. A execução local validou seis datasets Silver, quatro tabelas Gold e 33.819.106 ocorrências de produtos em pedidos, sem perdas ou multiplicações nas reconciliações Gold documentadas. Foram 186 testes aprovados na validação histórica e 192 testes sintéticos na revisão posterior de governação, sem reexecutar os dados reais. Azure Databricks é a plataforma-alvo; a implantação em nuvem não foi comprovada.

A [Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes) complementa o portfólio com monitoramento de SLA, backlog e alertas. Os projetos são pessoais, independentes da Avanade e dos seus clientes.

[Perfil completo](README.md) · [Portfólio](https://www.samuelmaia-analytics.com.br/) · [Currículo](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/)
