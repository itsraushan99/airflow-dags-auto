from __future__ import annotations

import sys
from pathlib import Path

import pendulum
from airflow.decorators import dag, task


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.append(str(SCRIPTS_DIR))


@dag(
    dag_id="generate_dag_documentation",
    description="Generate markdown documentation for all Airflow DAGs in this project.",
    schedule="@daily",
    start_date=pendulum.datetime(2026, 8, 16, tz="Asia/Calcutta"),
    catchup=False,
    tags=["documentation", "automation"],
)
def generate_dag_documentation():
    @task
    def build_documentation() -> str:
        from generate_dag_docs import generate_documentation

        output_path = PROJECT_ROOT / "Documentation" / "documentation.md"
        generate_documentation(PROJECT_ROOT / "dags", output_path)
        return str(output_path)

    build_documentation()


generate_dag_documentation()
