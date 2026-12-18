import json
import subprocess
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("sales-pipeline-mcp")
RUN_RESULTS = Path("/home/dmin/duckdb-dbt-airflow-agent/sales_project/target/run_results.json")
AIRFLOW_BIN = "/home/dmin/duckdb-dbt-airflow-agent/.venv/bin/airflow"
ENV = {
    "AIRFLOW_HOME": "/home/dmin/duckdb-dbt-airflow-agent/airflow_home",
    "PATH": "/home/dmin/duckdb-dbt-airflow-agent/.venv/bin:/usr/local/bin:/usr/bin:/bin",
}

@mcp.tool()
def get_pipeline_status() -> dict:
    """Return model and test status from the latest dbt run."""
    if not RUN_RESULTS.exists():
        return {"status": "no_run_found", "message": "target/run_results.json missing"}
    data = json.loads(RUN_RESULTS.read_text())
    results = [
        {
            "unique_id": r.get("unique_id"),
            "status": r.get("status"),
            "execution_time": r.get("execution_time"),
        }
        for r in data.get("results", [])
    ]
    return {
        "generated_at": data.get("metadata", {}).get("generated_at"),
        "results": results,
    }

@mcp.tool()
def trigger_pipeline_run() -> dict:
    """Trigger the sales_dbt_pipeline DAG in Airflow."""
    proc = subprocess.run(
        [AIRFLOW_BIN, "dags", "trigger", "sales_dbt_pipeline"],
        env={**ENV},
        capture_output=True,
        text=True,
    )
    return {
        "returncode": proc.returncode,
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")
