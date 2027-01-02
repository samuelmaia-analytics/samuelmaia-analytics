# Samuel Maia

**Português** · [English](README.en.md)

**Engenharia de Dados na Avanade · Lakehouse, qualidade, governança de dados e IA aplicada**

Trabalho na Avanade desde outubro de 2026, como Analyst, Data Engineering. Nos meus projetos pessoais, investigo como um pipeline pode mostrar de onde veio um dado, se ele passou nas verificações e por que foi liberado ou retido.

[Portfólio](https://www.samuelmaia-analytics.com.br/) · [LinkedIn](https://www.linkedin.com/in/samuelmaia-analytics/) · [Currículo em PDF](https://www.samuelmaia-analytics.com.br/assets/Samuel_Maia_Curriculo.pdf) · [E-mail](mailto:samuelmaia.carreira@gmail.com)

## Projetos em destaque

São projetos individuais, independentes da Avanade e de seus clientes.

### [Governed Analytics Platform (GAP)](https://github.com/samuelmaia-analytics/governed-analytics-platform-public)

Um dado inconsistente pode chegar ao relatório sem que ninguém saiba por quê. No GAP, contratos, testes e linhagem fazem parte do processamento, e o Publication Gate bloqueia, libera com alerta ou libera o dado, e grava o motivo.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/assets/diagramas/gap-pt-claro-celular.svg">
  <source media="(max-width: 640px)" srcset="docs/assets/diagramas/gap-pt-celular.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/diagramas/gap-pt-claro.svg">
  <img src="docs/assets/diagramas/gap-pt.svg" alt="Fluxo do GAP em quatro partes: preparar os dados, verificar na mesma execução, decidir por cinco critérios em ordem e liberar ou encerrar sem publicar." width="840">
</picture>

- **Falhas:** incluí 50 defeitos de propósito em um arquivo. O pipeline separou as 50 linhas na quarentena e processou o restante.
- **Nuvem:** em 30/12/2026, refiz os cálculos no Snowflake e no Microsoft Fabric com 99.441 pedidos reais e públicos da Olist. Os totais ficaram iguais aos do projeto.
- **Decisão:** uma checagem reprovada bloqueia, mesmo com nota média alta. O custo é parar mais vezes.
- **Limite:** foi uma execução em cada plataforma. O pipeline roda localmente, e Azure e AWS são arquiteturas de referência.

`Python` `SQL` `dbt` `DuckDB` `PostgreSQL` `Streamlit` · [Ver o aplicativo](https://governed-analytics-platform.streamlit.app/)

### [Azure Databricks Governed Lakehouse](https://github.com/samuelmaia-analytics/azure-databricks-governed-lakehouse)

Um join sem granularidade definida multiplica linhas e distorce a análise sem gerar erro. Separei pedidos e itens em fatos distintos e agreguei os itens antes do join.

- **Contagem:** na base pública completa do Instacart, 33.819.106 ocorrências de produtos foram reconciliadas sem perdas nem multiplicações.
- **Decisão:** item repetido interrompe a execução, em vez de ser removido em silêncio. O custo é investigar antes de publicar.
- **Limite:** a base completa rodou só localmente. No Databricks, as execuções foram manuais, com dados sintéticos.

`PySpark` `Delta Lake` `Databricks` `pytest` `Playwright`

### [Governed AI Foundry](https://github.com/samuelmaia-analytics/governed-ai-foundry)

Uma resposta de IA sem fonte não ajuda quem precisa justificar uma regra de dados. Este assistente cita o arquivo, as linhas e o hash do trecho usado e se abstém quando a base não sustenta a resposta.

- **Segurança:** ele só consulta. Não executa SQL, não grava e não publica.
- **Decisão:** usei busca por termos, que roda offline e pode ser conferida. O custo é perder perguntas escritas com outras palavras.
- **Limite:** a demonstração pública usa 8 documentos fictícios e não tem modelo de linguagem. Em 30 perguntas avaliadas, acertou o documento em 16 das 20 com resposta e se absteve em 6 das 10 sem resposta. Testei a integração com Azure AI Foundry e Microsoft Entra ID em um piloto privado.

`Python` `RAG` `TF-IDF` `MCP`

## Outros projetos

- [Central de Automação e Operações](https://github.com/samuelmaia-analytics/central-automacao-operacoes): SLA, backlog e alertas a partir do Pipefy, via GraphQL.
- [Churn Prediction](https://github.com/samuelmaia-analytics/churn-prediction): priorização de clientes e monitoramento de drift.
- [Revenue Intelligence](https://github.com/samuelmaia-analytics/revenue-intelligence-platform-suite): métricas de receita e retenção com definições únicas.
- [Contador de acessos na AWS](https://github.com/samuelmaia-analytics/aws-serverless-access-counter): trabalho de conclusão do AWS re/Start. Desenvolvi o projeto e o código; a solução não foi colocada em funcionamento na AWS.

## Competências

| Onde pratiquei | Tecnologias e práticas |
|---|---|
| Dados, em projetos | Python, SQL, PySpark, Delta Lake, dbt, DuckDB, PostgreSQL, modelagem dimensional |
| Governança, em projetos | Contratos, testes de qualidade, linhagem, reconciliação, quarentena, controle de publicação |
| IA e machine learning, em projetos | RAG, MCP, scikit-learn, XGBoost, MLflow |
| Governança de agentes de IA | Regras em AGENTS.md, permissões, agentes com escopo definido, criação e auditoria de skills |
| Entrega e aplicações, em projetos | GitHub Actions, pytest, Playwright, Docker, Gitleaks, Streamlit, FastAPI, GraphQL, n8n |
| Nuvem | Em execuções pontuais: Microsoft Fabric, Power BI e Snowflake com dados públicos reais; Azure Databricks e Azure AI Foundry com dados sintéticos. AWS em projeto de arquitetura, sem implantação |

## Formação

- **Concluídas:** pós-graduações em Ciência de Dados e em Inovação e Transformação Digital, Gran Centro Universitário, 2026; bacharelado em Administração, FAEL, 2024
- **Em andamento:** pós-graduações em Inteligência Artificial e em Arquitetura e Projetos de Cloud Computing, Gran Cursos
- **Curso:** AWS re/Start, Escola da Nuvem, 270 h, 2026

Fortaleza, CE, Brasil
