# Local AI-Assisted Data Engineering Pipeline

<<<<<<< HEAD
An offline, zero-cloud-cost data engineering and agentic governance pipeline built on Ubuntu 24.04 (WSL2)[cite: 1]. It combines embedded OLAP transformations, automated schema tests, DAG orchestration, and local LLM monitoring[cite: 1].

## Architecture & Components
- **Ingestion & Verification:** `load_data.py`, `verify.py`, and `build_deck.py`
- **SQL Transformations & Tests (`sales_project/`):** DuckDB + `dbt` staging models (`stg_customers.sql`, `stg_orders.sql`), mart (`customer_sales.sql`), and schema assertions (`schema.yml`)[cite: 1]
- **Orchestration:** Apache Airflow DAG sequencing `dbt_run_models` -> `dbt_test_models` (configured on port `8081`)[cite: 1]
- **Agentic Governance:** MCP server (`mcp_server/server.py`) and CrewAI agent (`crewai_agent/agent.py`) backed by Ollama (`llama3.1:8b` on `http://localhost:11434`)[cite: 1]
- **Docs & Assets:** Runbooks (`docs/local_ai_pipeline_documentation.docx`, `local_ai_pipeline_enriched_guide.docx`), slides (`demo_pipeline.pptx`, `project_demo.pptx`), and architecture diagrams[cite: 1, 2]

## Quickstart
1. Activate `.venv` and ensure Ollama is serving `llama3.1:8b`[cite: 1].
2. Load sample data and run `dbt run` and `dbt test` inside `sales_project/`[cite: 1].
3. Start Airflow (`AIRFLOW_HOME`, scheduler, API server on `8081`), launch `
=======
An offline, zero-cloud-cost data engineering and agentic governance pipeline built on Ubuntu 24.04 (WSL2). It combines embedded OLAP transformations, automated schema tests, DAG orchestration, and local LLM monitoring.

## Architecture & Components
- **Ingestion & Verification:** `load_data.py`, `verify.py`, and `build_deck.py`
- **SQL Transformations & Tests (`sales_project/`):** DuckDB + `dbt` staging models (`stg_customers.sql`, `stg_orders.sql`), mart (`customer_sales.sql`), and schema assertions (`schema.yml`)
- **Orchestration:** Apache Airflow DAG sequencing `dbt_run_models` -> `dbt_test_models` (configured on port `8081`)
- **Agentic Governance:** MCP server (`mcp_server/server.py`) and CrewAI agent (`crewai_agent/agent.py`) backed by Ollama (`llama3.1:8b` on `http://localhost:11434`)
- **Docs & Assets:** Runbooks (`docs/local_ai_pipeline_documentation.docx`, `local_ai_pipeline_enriched_guide.docx`), slides (`demo_pipeline.pptx`, `project_demo.pptx`), and architecture diagrams

## Quickstart
1. Activate `.venv` and ensure Ollama is serving `llama3.1:8b`.
2. Load sample data and run `dbt run` and `dbt test` inside `sales_project/`.
3. Start Airflow (`AIRFLOW_HOME`, scheduler, API server on `8081`), launch `mcp_server/server.py`, and run `crewai_agent/agent.py`.
>>>>>>> 35893c1 (Add root README summary)
