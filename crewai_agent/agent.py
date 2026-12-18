from crewai import LLM, Agent, Crew, Task
from crewai_tools import MCPServerAdapter
from mcp import StdioServerParameters

local_llm = LLM(
    model="openai/llama3.1:8b",
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

server_params = StdioServerParameters(
    command="/home/dmin/duckdb-dbt-airflow-agent/.venv/bin/python",
    args=["/home/dmin/duckdb-dbt-airflow-agent/mcp_server/server.py"],
)

with MCPServerAdapter(server_params) as tools:
    ops_agent = Agent(
        role="Data Pipeline Operations Engineer",
        goal="Check DuckDB/dbt/Airflow pipeline status and trigger runs via MCP tools.",
        backstory="You inspect dbt and Airflow outputs accurately and report status clearly.",
        tools=tools,
        llm=local_llm,
        verbose=True,
    )

    status_task = Task(
        description="Call get_pipeline_status and summarize each test result and timestamp.",
        expected_output="A clear summary of test statuses and timestamp.",
        agent=ops_agent,
    )

    crew = Crew(agents=[ops_agent], tasks=[status_task], verbose=True)
    print(crew.kickoff())
