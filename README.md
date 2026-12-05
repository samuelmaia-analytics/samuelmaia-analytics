# Samuel Maia

**Engenheiro de Dados | Python, SQL, PySpark, dbt e Azure | Lakehouse, Governança e Qualidade de Dados | Cloud, CI/CD e DevSecOps | Azure AI Foundry e IA Aplicada**

Atuo com Engenharia de Dados na Avanade (Analyst, Data Engineering), com foco em plataformas confiáveis, seguras e rastreáveis, da ingestão à publicação. Nos projetos pessoais, transformo problemas de qualidade, governança e IA em soluções com evidências verificáveis.

Sou graduado em Administração, pós-graduado em Ciência de Dados e em Inovação e Transformação Digital. Curso duas pós-graduações lato sensu na Gran Cursos, em Inteligência Artificial e Arquitetura e Projetos de Cloud Computing.

Atuo como **Analyst, Data Engineering na Avanade desde outubro de 2026**. Uso este espaço para trocar experiências sobre decisões de engenharia e governança. Os projetos abaixo são iniciativas pessoais, independentes da Avanade e de seus clientes.

[Portfólio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Currículo em PDF](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf)

## Projetos em destaque

### [Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)

Dados inconsistentes ou sem autorização podem comprometer decisões analíticas. Desenvolvi o GAP com Python, SQL, dbt, DuckDB, Streamlit e FastAPI, integrando contratos, qualidade, linhagem, privacidade e Publication Gate. A plataforma registra decisões auditáveis antes do consumo. Na edição de origem, implementei promoção governada de releases com GitHub Actions, GitHub Apps, Rulesets, Gitleaks, SHA-256, Ed25519 e revogação de credenciais temporárias. A promoção mais recente foi confirmada no GitHub, com aceite hospedado pendente. O Gate de dados permanece em `Needs Review`; as arquiteturas Azure e AWS são referências de evolução.

[Explorar o código](https://github.com/samuelmaia-analytics/governed-analytics-platform-public) · [Abrir Streamlit](https://governed-analytics-platform.streamlit.app/)

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)

Para reduzir respostas de IA sem evidência e preservar o controle de acesso e consumo, desenvolvi RAG com TF-IDF, citações verificáveis, abstenção e MCP autenticado de leitura em loopback. Validei um piloto privado com Azure AI Foundry (Microsoft Foundry), GPT-4.1 Mini, Responses API, agentes versionados, Microsoft Entra ID e Azure RBAC, sem chaves locais. A demonstração pública recupera evidências sintéticas offline, sem inferência externa; o piloto confirmou a integração autenticada. Orçamento persistente, limites de tokens, idempotência e fallback foram validados localmente, sem transferir decisões do Publication Gate à IA.

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

Para evitar distorções entre ingestão e consumo, implementei um Lakehouse com Python, PySpark, Delta Lake, camadas Raw/Bronze/Silver/Gold/Quarantine, schemas explícitos e Publication Gate. A execução local validou seis datasets Silver, quatro tabelas Gold e 33.819.106 ocorrências de produtos em pedidos, sem perdas ou multiplicações nas reconciliações Gold documentadas. Foram 186 testes aprovados na validação histórica e 192 testes sintéticos na revisão posterior de governança, sem reexecutar os dados reais. Azure Databricks é a plataforma-alvo; a implantação em nuvem não foi comprovada.

[Consultar a implementação e as evidências](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

## Projeto complementar

### [Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes)

Acompanhar workflows dispersos dificulta identificar atrasos, pendências sem responsável e prioridades. Desenvolvi uma aplicação com **Python, SQL, DuckDB e Streamlit**, integrada ao Pipefy via **API/GraphQL**, que consolida SLA, backlog, alertas e regras de criticidade. A visão consolidada permite identificar demandas vencidas, sem responsável ou prioritárias em um único lugar. A demonstração pode usar dados de exemplo quando a integração não está disponível; ganhos de tempo não foram medidos.

[Consultar o repositório](https://github.com/samuelmaia-analytics/central-automacao-operacoes) · [Abrir demonstração](https://central-automacao-operacoes.streamlit.app/)

## Competências técnicas

- **Engenharia de dados:** Python, SQL, PySpark, ETL/ELT, modelagem analítica, dbt, DuckDB, Delta Lake.
- **Qualidade e governança:** Data Contracts, Data Quality, lineage, validações, reconciliação, Publication Gate e controles de privacidade.
- **Aplicações e automação:** Streamlit, FastAPI, Power BI, APIs REST/GraphQL, n8n, Prefect, DAX.
- **Ferramentas e cloud:** Azure Databricks, AWS, Git, Git Worktrees, GitHub Actions, Apps, Rulesets, CI/CD, Docker, pytest, Ruff, mypy, Gitleaks, SHA-256, Ed25519 e revogação de tokens.
- **IA aplicada:** RAG com TF-IDF e citações verificáveis, MCP autenticado em loopback, Azure AI Foundry, GPT-4.1 Mini, Responses API, agentes versionados, Entra ID e RBAC no piloto privado, além de controles persistentes de FinOps validados localmente.

Estudo Microsoft Fabric, com foco em Real-Time Intelligence.

## Formação

- Pós-graduação lato sensu em Inteligência Artificial — Gran Cursos, em andamento.
- Pós-graduação lato sensu em Arquitetura e Projetos de Cloud Computing — Gran Cursos, em andamento.
- Pós-graduação em Inovação e Transformação Digital — Gran Faculdade, 2026.
- Pós-graduação em Ciência de Dados — Gran Faculdade, 2026.
- Bacharelado em Administração — FAEL, 2024.
- AWS re/Start — Escola da Nuvem, 2026.

## Professional overview

I am currently pursuing two lato sensu postgraduate programs at Gran Cursos, in Artificial Intelligence and Cloud Computing Architecture and Projects.

I work at Avanade as Analyst, Data Engineering. My personal portfolio covers data architecture, analytics engineering, governance and applied AI. My flagship project, Governed Analytics Platform (GAP), demonstrates governed analytics and publication controls. Governed AI Foundry offers an offline RAG demo with synthetic data, verifiable citations and authenticated read-only MCP on loopback. I validated Azure AI Foundry (Microsoft Foundry), GPT-4.1 Mini, Responses API and versioned agents in a private pilot using Microsoft Entra ID and Azure RBAC. The source project implements governed releases using GitHub Apps, Rulesets, Actions, SHA-256 manifests, Ed25519 signatures and token revocation. External inference is disabled in the public demo. Persistent FinOps controls were validated locally, and the Publication Gate operates independently of assistant responses. The PySpark and Delta Lake project was validated locally and targets Azure Databricks. I am currently learning Microsoft Fabric.

## Outros projetos e contato

Outros estudos e implementações estão disponíveis na [lista de repositórios](https://github.com/samuelmaia-analytics?tab=repositories). Seus escopos, resultados e limitações são descritos nas respectivas documentações.

**Fortaleza, CE** · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Portfólio](https://www.samuelmaia-analytics.com.br/) · [E-mail](mailto:samuelmaia.carreira@gmail.com)
