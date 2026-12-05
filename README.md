# Samuel Maia

**Engenharia de Dados | Analytics Engineering | Cloud Architecture | Data Governance | DevSecOps | IA Aplicada**

Estruturo pipelines e produtos analíticos com contratos, qualidade e rastreabilidade. Minha formação em Administração e Ciência de Dados conecta os processos de negócio às decisões de arquitetura, governança e IA aplicada.

Atuo como **Analyst, Data Engineering na Avanade desde outubro de 2026**. Uso este espaço para trocar experiências sobre decisões de engenharia e governança. Os projetos abaixo são iniciativas pessoais, independentes da Avanade e de seus clientes.

[Portfólio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Currículo em PDF](https://samuelmaia-analytics.github.io/samuelmaia-analytics/assets/Samuel_Maia_Curriculo.pdf)

## Projetos em destaque

### [Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)

O GAP é o projeto principal do meu portfólio. Desenvolvi a plataforma para verificar contratos, qualidade e privacidade durante o processamento e registrar a decisão de publicação antes do consumo. O pipeline local usa Python, SQL, dbt e DuckDB.

O Streamlit demonstra os controles de governança e apresenta arquiteturas de referência Azure e AWS, identificadas como propostas de evolução. Na edição de origem, implementei promoção governada de releases com GitHub Apps, Rulesets, Actions, SHA-256, Ed25519 e revogação de credenciais temporárias. A última promoção foi confirmada no GitHub; o aceite funcional hospedado permanece pendente. O Publication Gate de dados segue em `Needs Review`.

[Explorar o código](https://github.com/samuelmaia-analytics/governed-analytics-platform-public) · [Abrir Streamlit](https://governed-analytics-platform.streamlit.app/)

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)

Implementei uma demonstração pública de RAG local com contrato sintético, citações verificáveis por fonte e hash, e MCP de leitura autenticado em loopback. A demonstração funciona offline após a instalação e se abstém quando falta evidência.

Validei em piloto privado o Azure AI Foundry (Microsoft Foundry), deployment GPT-4.1 Mini, Responses API e agentes versionados, com Microsoft Entra ID e Azure RBAC, sem autenticação por chaves locais. Os controles locais de FinOps incluem orçamento persistente, limites de tokens, idempotência, registro de consumo e fallback. A inferência externa permanece desabilitada na demonstração pública. O Publication Gate decide sobre publicação independentemente das respostas do assistente.

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

Pipelines de pedidos e produtos precisam preservar integridade entre ingestão e consumo. Implementei um Lakehouse com **PySpark, Delta Lake e Python**, camadas Raw/Bronze/Silver/Gold/Quarantine, schemas explícitos, reconciliações e controle de publicação. A execução local documentada produziu **seis datasets Silver e quatro tabelas Gold**, com **186 testes automatizados**. A arquitetura tem Azure Databricks como plataforma-alvo, com implantação em nuvem como evolução futura.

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
