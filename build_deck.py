from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(15, 39, 71)
TEAL = RGBColor(13, 115, 119)
DARK = RGBColor(33, 37, 41)
LIGHT_BG = RGBColor(245, 248, 250)

slides = [
    (
        "Local AI-Assisted Data Engineering Pipeline",
        "DuckDB + dbt + Apache Airflow + MCP + CrewAI + Ollama (llama3.1:8b)",
        [
            "Environment: Ubuntu 24.04 LTS (WSL2) | Python .venv | Local LLM: ollama/llama3.1:8b",
            "Goal: Run local SQL models, quality checks, and agent status checks without cloud token limits",
            "Scope: Task 1 (DuckDB & dbt), Task 2 (Airflow DAG), Task 3 (MCP Server & CrewAI Agent)",
        ],
    ),
    (
        "Core Technology Stack & Definitions",
        "Definitions for every component in the pipeline",
        [
            "DuckDB: Embedded in-process OLAP SQL database for fast local analytical queries",
            "dbt: SQL-first transformation tool that builds models and runs automated data quality tests",
            "Apache Airflow: Workflow orchestrator scheduling DAGs, task dependencies, and retries",
            "MCP (Model Context Protocol): Standard interface exposing tools and data to AI agents",
            "CrewAI & Ollama: Role-based agents running open-weight models locally on your machine",
        ],
    ),
    (
        "Task 1: DuckDB + dbt Transformation & Tests",
        "Building staging models and automated assertions in sales_project/",
        [
            "Initialize sales_project/ with dbt-duckdb pointing to a local DuckDB database",
            "Build staging models (stg_customers, stg_orders) and schema.yml tests (not_null, unique)",
            "Run dbt run and dbt test to generate target/run_results.json",
            "Verified tests: not_null_stg_customers_customer_id, not_null_stg_orders_order_id, unique_stg_customers_customer_id",
        ],
    ),
    (
        "Task 2: Apache Airflow Orchestration",
        "Automating dbt_run_models -> dbt_test_models on port 8081",
        [
            "Set AIRFLOW_HOME=~/duckdb-dbt-airflow-agent/airflow_home inside .venv",
            "Define sales_dbt_pipeline DAG with BashOperator tasks and trigger_rule=all_success",
            "Run airflow scheduler -D and airflow api-server --port 8081 (port 8080 kept free for Jenkins)",
            "Verified UI result: Green status bar with Total: 4.61s duration on dbt_test_models",
        ],
    ),
    (
        "Task 3: MCP Server + CrewAI Agent + Ollama",
        "Exposing pipeline status and run triggers to a local tool-calling LLM",
        [
            "Implement mcp_server/server.py with get_pipeline_status() and trigger_pipeline_run()",
            "Read target/run_results.json to report generated_at, test IDs, pass/fail status, and timing",
            "Serve ollama/llama3.1:8b locally on http://localhost:11434 for tool-calling support",
            "Connect CrewAI agent via StdioServerParameters and MCPServerAdapter in crewai_agent/agent.py",
        ],
    ),
]

for idx, (title_text, subtitle_text, bullets) in enumerate(slides):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = NAVY if idx == 0 else LIGHT_BG

    title_box = slide.shapes.add_textbox(Inches(0.7), Inches(0.45), Inches(11.9), Inches(0.9))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(30 if idx == 0 else 26)
    p_title.font.bold = True
    p_title.font.color.rgb = RGBColor(255, 255, 255) if idx == 0 else NAVY

    sub_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.25), Inches(11.9), Inches(0.55))
    tf_sub = sub_box.text_frame
    tf_sub.word_wrap = True
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = subtitle_text
    p_sub.font.size = Pt(16)
    p_sub.font.italic = True
    p_sub.font.color.rgb = RGBColor(180, 220, 225) if idx == 0 else TEAL

    body_box = slide.shapes.add_textbox(Inches(0.85), Inches(2.05), Inches(11.6), Inches(4.8))
    tf_body = body_box.text_frame
    tf_body.word_wrap = True
    for b_idx, line in enumerate(bullets):
        p = tf_body.paragraphs[0] if b_idx == 0 else tf_body.add_paragraph()
        p.text = f"- {line}"
        p.font.size = Pt(18)
        p.space_after = Pt(14)
        p.font.color.rgb = RGBColor(240, 244, 248) if idx == 0 else DARK

output_path = "/home/dmin/duckdb-dbt-airflow-agent/project_demo_full.pptx"
prs.save(output_path)
print("Saved:", output_path)
