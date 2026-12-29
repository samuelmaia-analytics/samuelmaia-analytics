# Samuel Maia

**Data Engineer | Analytics Engineering at Avanade | Cloud & Lakehouse | Data Governance | Applied AI**

Atuo com Engenharia de Dados na Avanade desde outubro de 2026, no cargo de Analyst, Data Engineering. Minha trajetória conecta tecnologia, operações e negócio, com foco em transformar dados em informações confiáveis para apoiar decisões.

Nos meus projetos pessoais, busco garantir qualidade, preservar a rastreabilidade, controlar a publicação e aplicar inteligência artificial de forma responsável. Compartilho implementações, decisões de arquitetura e aprendizados para trocar experiências com outros profissionais. Esses projetos são independentes da Avanade e de seus clientes.

[Portfólio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Currículo em PDF](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf)

## Projetos em destaque

### [Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)

Uma análise só é confiável quando existe clareza sobre a origem, a qualidade e a autorização de uso dos dados. Desenvolvi o GAP para incorporar essas verificações ao pipeline, com contratos, testes de qualidade, linhagem, controles de privacidade e Publication Gate. A plataforma permite investigar inconsistências e registrar decisões auditáveis antes do consumo. Na edição de origem, implementei promoção governada de releases com GitHub Actions, GitHub Apps, Rulesets, Gitleaks, SHA-256, Ed25519 e revogação de credenciais temporárias. A última promoção foi confirmada no GitHub; o aceite hospedado permanece pendente. O Gate de dados segue em `Needs Review`, com publicação restrita. Azure e AWS são arquiteturas de referência; o processamento implementado é local.

Duas escolhas técnicas de dezembro de 2026, na edição de origem, que é privada:

- **Publicar só depois da decisão registrada no PostgreSQL.** A publicação e a exportação para o Power BI exigem uma aprovação do gate. Cada publicação feita por comando fica associada a uma decisão que pode ser consultada depois; em troca, nada é publicado quando o banco está indisponível.
- **Gerar os códigos publicados com chave secreta.** A camada publicada, o Power BI e o dbt usam a mesma função HMAC-SHA-256. Quem tem os IDs originais não consegue recalcular os códigos sem a chave; em troca, perder ou trocar a chave exige gerar todas as saídas de novo.

[Explorar o código](https://github.com/samuelmaia-analytics/governed-analytics-platform-public) · [Abrir Streamlit](https://governed-analytics-platform.streamlit.app/)

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)

Como aplicar IA à governança de dados sem perder o controle sobre a origem das respostas, o acesso e os custos? Desenvolvi um assistente RAG com TF-IDF que recupera evidências, apresenta citações verificáveis e se abstém quando a base não sustenta uma resposta. Validei a integração com Azure AI Foundry (Microsoft Foundry), GPT-4.1 Mini, Responses API e agentes versionados em um piloto privado, com Entra ID e RBAC, sem chaves locais. Também validei localmente orçamento persistente, limites de tokens, idempotência e fallback. A demonstração pública usa dados sintéticos, funciona offline e oferece MCP autenticado de leitura em loopback. O assistente não decide sobre publicação.

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

Processar grandes volumes de dados é apenas parte do desafio: as informações precisam manter a integridade e chegar ao consumo com a granularidade correta. Implementei um Lakehouse com PySpark e Delta Lake, schemas explícitos, camadas Raw/Bronze/Silver/Gold/Quarantine, regras de qualidade, Publication Gate e modelagem dimensional. Na execução local, validei seis datasets Silver e quatro tabelas Gold, incluindo 33.819.106 ocorrências de produtos em pedidos, sem perdas ou multiplicações nas reconciliações Gold documentadas. Foram 186 testes aprovados na validação histórica e 192 testes sintéticos na revisão posterior, sem reprocessar o dataset completo. Azure Databricks é a plataforma-alvo; a implantação em nuvem não foi comprovada.

[Consultar a implementação e as evidências](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

## Projeto complementar

### [Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes)

Quando informações operacionais ficam dispersas entre workflows, acompanhar prazos e definir prioridades se torna mais difícil. Desenvolvi uma central analítica integrada ao Pipefy via API/GraphQL, com Python, SQL, DuckDB e Streamlit, para consolidar SLA, backlog, criticidade e alertas. A aplicação permite identificar demandas vencidas, sem responsável ou prioritárias, com validações de qualidade e rastreabilidade antes da publicação. Há um modo de demonstração quando a integração não está configurada; ganhos de tempo não foram medidos.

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

I work in Data Engineering at Avanade (Analyst, Data Engineering), connecting technology, operations and business needs. My independent personal projects explore how to make data reliable, traceable and safe to publish, and how to apply AI responsibly.

GAP integrates quality, privacy and publication decisions into the local pipeline, with auditable evidence and governed releases in the source edition. In that private edition, publishing and the Power BI export require an approved decision in PostgreSQL, and published codes are keyed with a secret, so they cannot be recomputed from the original IDs alone. The data gate remains in Needs Review; Azure and AWS are reference architectures. Governed AI Foundry demonstrates offline retrieval, verifiable citations and authenticated read-only MCP with synthetic data. A private pilot validated Azure AI Foundry integration using Entra ID and RBAC; persistent FinOps controls were validated locally. The assistant does not make publication decisions. My PySpark and Delta Lake project validated six Silver datasets and four Gold tables locally, including 33,819,106 product occurrences in orders, with no losses or multiplication in the documented Gold reconciliations. Azure Databricks remains the target platform, not a verified cloud deployment. I am currently learning Microsoft Fabric and pursuing postgraduate studies in Artificial Intelligence and Cloud Computing Architecture and Projects.

## Outros projetos e contato

Outros estudos e implementações estão disponíveis na [lista de repositórios](https://github.com/samuelmaia-analytics?tab=repositories). Seus escopos, resultados e limitações são descritos nas respectivas documentações.

**Fortaleza, CE** · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Portfólio](https://www.samuelmaia-analytics.com.br/) · [E-mail](mailto:samuelmaia.carreira@gmail.com)
