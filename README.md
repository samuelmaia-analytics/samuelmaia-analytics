# Samuel Maia

**Data Engineer | Analytics Engineering at Avanade | Cloud & Lakehouse | Data Governance | Applied AI**

Atuo com Engenharia de Dados na Avanade desde outubro de 2026, no cargo de Analyst, Data Engineering. Minha trajetória conecta tecnologia, operações e negócio, com foco em transformar dados em informações confiáveis para apoiar decisões.

Nos meus projetos pessoais, busco garantir qualidade, preservar a rastreabilidade, controlar a publicação e aplicar inteligência artificial de forma responsável. Compartilho implementações, decisões de arquitetura e aprendizados para trocar experiências com outros profissionais. Esses projetos são independentes da Avanade e de seus clientes.

[Portfólio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Currículo em PDF](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf)

## Projetos em destaque

### [Governed Analytics Platform](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)

Uma análise só é confiável quando existe clareza sobre a origem, a qualidade e a autorização de uso dos dados. Desenvolvi o GAP para incorporar essas verificações ao pipeline, com contratos, testes de qualidade, linhagem, controles de privacidade e Publication Gate. A plataforma permite investigar inconsistências e registrar decisões auditáveis antes do consumo. Em quatro execuções locais com o n8n, em 29 e 30/12/2026, o pipeline parou quando faltou um arquivo e quando uma checagem de qualidade reprovou. Na última, separou na Quarantine as 50 linhas com defeitos incluídos de propósito e processou o restante. Em 30/12/2026, carreguei 311.532 linhas da base pública do Olist no Microsoft Fabric e no Snowflake e apliquei as mesmas regras em cada plataforma. Os 635 totais conferidos coincidiram com os aprovados; no Fabric, três medidas do Power BI também coincidiram. O painel passou a mostrar os totais reais em receita, vendedores e retenção, sem linhas individuais e só com autorização para o SHA-256 exato do arquivo. As cargas no Fabric e no Snowflake foram testes manuais, sem linhas inválidas nos arquivos, e o site não se conecta a essas plataformas. O pipeline principal é local, e Azure e AWS são arquiteturas de referência. A suíte local de 30/12/2026 teve 1.883 testes aprovados e 46 ignorados.

Duas escolhas técnicas de dezembro de 2026, disponíveis no código público:

- **Publicar só depois da decisão registrada no PostgreSQL.** A publicação e a exportação para o Power BI exigem uma aprovação do gate. Cada publicação feita por comando fica associada a uma decisão que pode ser consultada depois; em troca, nada é publicado quando o banco está indisponível.
- **Gerar os códigos publicados com chave secreta.** A camada publicada, o Power BI e o dbt usam a mesma função HMAC-SHA-256. Quem tem os IDs originais não consegue recalcular os códigos sem a chave; em troca, perder ou trocar a chave exige gerar todas as saídas de novo.

[Explorar o código](https://github.com/samuelmaia-analytics/governed-analytics-platform-public) · [Abrir Streamlit](https://governed-analytics-platform.streamlit.app/)

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)

Como aplicar IA à governança de dados sem perder o controle sobre a origem das respostas, o acesso e os custos? Desenvolvi um assistente RAG com TF-IDF que recupera evidências, apresenta citações verificáveis e se abstém quando a base não sustenta uma resposta. Validei a integração com Azure AI Foundry (Microsoft Foundry), GPT-4.1 Mini, Responses API e agentes versionados em um piloto privado, com Entra ID e RBAC, sem chaves locais. Também validei localmente orçamento persistente, limites de tokens, idempotência e fallback. A demonstração pública usa dados sintéticos, funciona offline e oferece MCP autenticado de leitura em loopback. O assistente não decide sobre publicação.

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

Processar grandes volumes de dados é apenas parte do desafio: as informações precisam manter a integridade e chegar ao consumo com a granularidade correta. Implementei um Lakehouse com PySpark e Delta Lake, schemas explícitos, camadas Raw/Bronze/Silver/Gold/Quarantine, regras de qualidade, Publication Gate e modelagem dimensional. Com a base completa, na execução local, validei seis datasets Silver e quatro tabelas Gold, incluindo 33.819.106 ocorrências de produtos em pedidos, sem perdas ou multiplicações nas reconciliações Gold documentadas. Em 27/12/2026, o mesmo pipeline rodou no Azure Databricks e no Databricks Free Edition com dados sintéticos, e os totais coincidiram nos dois ambientes. O projeto também registra a origem de cada tabela, o histórico das execuções e alertas de falha. Em 30/12/2026, o CI aprovou 567 testes automatizados e 43 de navegador. As execuções na nuvem foram manuais; agendamento e volume real no Databricks ainda não foram validados.

[Consultar a implementação e as evidências](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

## Projeto complementar

### [Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes)

Quando informações operacionais ficam dispersas entre workflows, acompanhar prazos e definir prioridades se torna mais difícil. Desenvolvi uma central analítica integrada ao Pipefy via API/GraphQL, com Python, SQL, DuckDB e Streamlit, para consolidar SLA, backlog, criticidade e alertas. A aplicação permite identificar demandas vencidas, sem responsável ou prioritárias, com validações de qualidade e rastreabilidade antes da publicação. Há um modo de demonstração quando a integração não está configurada; ganhos de tempo não foram medidos.

[Consultar o repositório](https://github.com/samuelmaia-analytics/central-automacao-operacoes) · [Abrir demonstração](https://central-automacao-operacoes.streamlit.app/)

## Competências técnicas

- **Engenharia de dados:** Python, SQL, PySpark, ETL/ELT, modelagem analítica, dbt, DuckDB, Delta Lake.
- **Qualidade e governança:** Data Contracts, Data Quality, lineage, validações, reconciliação, Publication Gate e controles de privacidade.
- **Aplicações e automação:** Streamlit, FastAPI, Power BI, APIs REST/GraphQL, n8n, Prefect, DAX.
- **Ferramentas e cloud:** Azure Databricks, AWS, Git, GitHub Actions, CI/CD, Docker, pytest, Ruff, mypy e Gitleaks.
- **IA aplicada:** RAG com TF-IDF e citações verificáveis, MCP autenticado em loopback, Azure AI Foundry, GPT-4.1 Mini, Responses API, agentes versionados, Entra ID e RBAC no piloto privado, além de controles persistentes de FinOps validados localmente.

Estudo Microsoft Fabric, com foco em Real-Time Intelligence, e já testei uma carga do GAP em Lakehouse, com Spark SQL e Power BI.

## Formação

- Pós-graduação lato sensu em Inteligência Artificial — Gran Cursos, em andamento.
- Pós-graduação lato sensu em Arquitetura e Projetos de Cloud Computing — Gran Cursos, em andamento.
- Pós-graduação em Inovação e Transformação Digital — Gran Faculdade, 2026.
- Pós-graduação em Ciência de Dados — Gran Faculdade, 2026.
- Bacharelado em Administração — FAEL, 2024.
- AWS re/Start — Escola da Nuvem, 2026.

## Professional overview

I work in Data Engineering at Avanade (Analyst, Data Engineering), connecting technology, operations and business needs. My independent personal projects explore how to make data reliable, traceable and safe to publish, and how to apply AI responsibly.

GAP integrates quality, privacy and publication decisions into the local pipeline, with auditable evidence and governed releases in the source edition. Publishing and the Power BI export require an approved decision in PostgreSQL, and published codes are keyed with a secret, so they cannot be recomputed from the original IDs alone. In four local n8n executions, on December 29 and 30, 2026, the pipeline stopped when a file was missing and when a quality check failed, and set 50 deliberately defective rows aside in Quarantine. On December 30, 2026, I loaded 311,532 rows of the public Olist data into Microsoft Fabric and Snowflake and applied the same rules on each platform. All 635 totals checked matched the approved ones; in Fabric, three Power BI measures matched too. The dashboard now shows the real totals for revenue, sellers and retention, with no individual rows and only when the exact file is authorized. The Fabric and Snowflake loads were manual tests, and the site does not connect to either platform. Azure and AWS are reference architectures. Governed AI Foundry demonstrates offline retrieval, verifiable citations and authenticated read-only MCP with synthetic data. A private pilot validated Azure AI Foundry integration using Entra ID and RBAC; persistent FinOps controls were validated locally. The assistant does not make publication decisions. My PySpark and Delta Lake project validated six Silver datasets and four Gold tables locally, including 33,819,106 product occurrences in orders, with no losses or multiplication in the documented Gold reconciliations. On December 27, 2026, the same pipeline ran on Azure Databricks and Databricks Free Edition with synthetic data, with matching totals. These were manual runs; scheduling and full data volume on Databricks are not validated yet. I am still learning Microsoft Fabric and am pursuing postgraduate studies in Artificial Intelligence and Cloud Computing Architecture and Projects.

## Outros projetos e contato

Outros estudos e implementações estão disponíveis na [lista de repositórios](https://github.com/samuelmaia-analytics?tab=repositories). Seus escopos, resultados e limitações são descritos nas respectivas documentações.

**Fortaleza, CE** · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Portfólio](https://www.samuelmaia-analytics.com.br/) · [E-mail](mailto:samuelmaia.carreira@gmail.com)
