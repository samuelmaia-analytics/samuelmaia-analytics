# Samuel Maia

**Data Engineer | Analytics Engineering | Governança de Dados**

Estruturo pipelines e produtos analíticos para que equipes de negócio possam confiar nos indicadores e equipes técnicas consigam investigar sua origem. Minha formação em Administração e Ciência de Dados conecta o entendimento de processos às decisões de engenharia, qualidade e governança.

Atuo na **Avanade como Analyst, Data Engineering (Engenheiro de Dados Pleno) desde outubro de 2026**. Meu foco profissional está em plataformas modernas de dados, arquitetura Lakehouse, qualidade, governança e automação, com conhecimentos em Azure Databricks, Databricks AI/BI, Microsoft Fabric Real-Time Intelligence, GitHub Copilot e IA agêntica. Uso este espaço para trocar experiências sobre decisões de engenharia e governança. Os projetos abaixo são iniciativas pessoais, independentes da Avanade e de seus clientes.

[Portfólio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Currículo em PDF](https://samuelmaia-analytics.github.io/samuelmaia-analytics/assets/Samuel_Maia_Curriculo.pdf)

## Projetos em destaque

### [Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)

Quando dados inconsistentes chegam a um painel executivo, rastrear a origem do problema exige mais do que revisar o indicador. Desenvolvi o GAP para verificar contratos, qualidade e privacidade durante o processamento e registrar a decisão de publicação antes do consumo. O pipeline local usa Python, SQL, dbt e DuckDB.

A plataforma registra decisões de publicação com critérios explícitos para aprovação, revisão ou bloqueio. Inclui API FastAPI e assistente RAG de governança. No Streamlit oficial, confirmei visualmente as arquiteturas de referência Azure e AWS, distinguindo o fluxo local implementado (AS-IS) das propostas em nuvem (TO-BE). A exibição autorizada verifica integridade SHA-256, autorização e revogação, com alternativa textual em caso de falha. Os cinco checks do repositório público passaram em 28/11/2026. O Publication Gate de dados permanece em **Needs Review**, sem liberação de dados ou artefatos restritos.

[Explorar o código](https://github.com/samuelmaia-analytics/governed-analytics-platform-public) · [Abrir Streamlit](https://governed-analytics-platform.streamlit.app/)

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

Pipelines de pedidos e produtos precisam preservar integridade entre ingestão e consumo. Implementei um Lakehouse com **PySpark, Delta Lake e Python**, camadas Raw/Bronze/Silver/Gold/Quarantine, schemas explícitos, reconciliações e controle de publicação. A execução local documentada produziu **seis datasets Silver e quatro tabelas Gold**, com **186 testes automatizados**. A arquitetura tem Azure Databricks como plataforma-alvo; a implantação em nuvem não está comprovada.

[Consultar a implementação e as evidências](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

### [Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes)

Acompanhar workflows dispersos dificulta identificar atrasos, pendências sem responsável e prioridades. Desenvolvi uma aplicação com **Python, SQL, DuckDB e Streamlit**, integrada ao Pipefy via **API/GraphQL**, que consolida SLA, backlog, alertas e regras de criticidade. A visão consolidada permite identificar demandas vencidas, sem responsável ou prioritárias em um único lugar. A demonstração pode usar dados de exemplo quando a integração não está disponível; ganhos de tempo não foram medidos.

[Consultar o repositório](https://github.com/samuelmaia-analytics/central-automacao-operacoes) · [Abrir demonstração](https://central-automacao-operacoes.streamlit.app/)

## Competências técnicas

- **Engenharia de dados:** Python, SQL, PySpark, ETL/ELT, modelagem analítica, dbt, DuckDB, Delta Lake.
- **Qualidade e governança:** Data Contracts, Data Quality, lineage, validações, reconciliação, Publication Gate e controles de privacidade.
- **Aplicações e automação:** Streamlit, FastAPI, Power BI, APIs REST/GraphQL, n8n.
- **Ferramentas e cloud:** Azure Databricks, AWS, Git, GitHub Actions, pytest, Ruff e mypy.
- **IA aplicada:** assistente RAG com TF-IDF local, citações e integração opcional à OpenAI mediante consentimento.

As tecnologias estão distribuídas entre projetos distintos: **PySpark e Delta Lake são utilizados no Lakehouse, não no GAP**.

## Formação

- Pós-graduação em Inovação e Transformação Digital — Gran Faculdade, 2026.
- Pós-graduação em Ciência de Dados — Gran Faculdade, 2026.
- Bacharelado em Administração — FAEL, 2024.
- AWS re/Start — Escola da Nuvem, 2026.

## Outros projetos e contato

Outros estudos e implementações estão disponíveis na [lista de repositórios](https://github.com/samuelmaia-analytics?tab=repositories). Seus escopos, resultados e limitações são descritos nas respectivas documentações.

**Fortaleza, CE** · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Portfólio](https://www.samuelmaia-analytics.com.br/) · [E-mail](mailto:samuelmaia.carreira@gmail.com)
