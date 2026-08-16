# Airflow DAG Documentation

Generated at `2026-08-16T16:40:51+00:00` from `/opt/airflow/dags`.

## Summary

| Metric | Value |
| --- | --- |
| DAG count | `4` |
| Import error count | `0` |
| Total task count | `13` |

## Import Errors

No DAG import errors found.

## DAGs

## `daily_data_quality_checks`

No description provided.

| Property | Value |
| --- | --- |
| Schedule | `0 0 * * *` |
| Start date | `2026-08-01T00:00:00+00:00` |
| End date | `Not set` |
| Catchup | `False` |
| Max active runs | `16` |
| Owner | `data-quality-team` |
| Tags | `daily`, `data-quality`, `example` |
| Task count | `4` |

### Tasks

| Task ID | Operator | Owner | Retries | Trigger Rule | Pool | Downstream |
| --- | --- | --- | --- | --- | --- | --- |
| `extract_dataset_profile` | `_PythonDecoratedOperator` | `data-quality-team` | `2` | `all_success` | `default_pool` | `run_quality_rules` |
| `publish_quality_summary` | `_PythonDecoratedOperator` | `data-quality-team` | `2` | `all_success` | `default_pool` | None |
| `run_quality_rules` | `_PythonDecoratedOperator` | `data-quality-team` | `2` | `all_success` | `default_pool` | `summarize_quality_results` |
| `summarize_quality_results` | `_PythonDecoratedOperator` | `data-quality-team` | `2` | `all_success` | `default_pool` | `publish_quality_summary` |

## `daily_marketing_campaign_metrics`

No description provided.

| Property | Value |
| --- | --- |
| Schedule | `0 0 * * *` |
| Start date | `2026-08-15T00:00:00+00:00` |
| End date | `Not set` |
| Catchup | `False` |
| Max active runs | `16` |
| Owner | `marketing-team` |
| Tags | `daily`, `example`, `marketing` |
| Task count | `4` |

### Tasks

| Task ID | Operator | Owner | Retries | Trigger Rule | Pool | Downstream |
| --- | --- | --- | --- | --- | --- | --- |
| `calculate_campaign_metrics` | `_PythonDecoratedOperator` | `marketing-team` | `2` | `all_success` | `default_pool` | `rank_campaigns` |
| `extract_campaign_events` | `_PythonDecoratedOperator` | `marketing-team` | `2` | `all_success` | `default_pool` | `calculate_campaign_metrics` |
| `publish_campaign_report` | `_PythonDecoratedOperator` | `marketing-team` | `2` | `all_success` | `default_pool` | None |
| `rank_campaigns` | `_PythonDecoratedOperator` | `marketing-team` | `2` | `all_success` | `default_pool` | `publish_campaign_report` |

## `daily_sales_summary`

No description provided.

| Property | Value |
| --- | --- |
| Schedule | `0 0 * * *` |
| Start date | `2026-08-01T00:00:00+00:00` |
| End date | `Not set` |
| Catchup | `False` |
| Max active runs | `16` |
| Owner | `data-team` |
| Tags | `daily`, `example`, `sales` |
| Task count | `4` |

### Tasks

| Task ID | Operator | Owner | Retries | Trigger Rule | Pool | Downstream |
| --- | --- | --- | --- | --- | --- | --- |
| `extract_orders` | `_PythonDecoratedOperator` | `data-team` | `2` | `all_success` | `default_pool` | `validate_orders` |
| `publish_summary` | `_PythonDecoratedOperator` | `data-team` | `2` | `all_success` | `default_pool` | None |
| `summarize_by_region` | `_PythonDecoratedOperator` | `data-team` | `2` | `all_success` | `default_pool` | `publish_summary` |
| `validate_orders` | `_PythonDecoratedOperator` | `data-team` | `2` | `all_success` | `default_pool` | `summarize_by_region` |

## `generate_dag_documentation`

Generate markdown documentation for all Airflow DAGs in this project.

| Property | Value |
| --- | --- |
| Schedule | `0 0 * * *` |
| Start date | `2026-08-15T18:30:00+00:00` |
| End date | `Not set` |
| Catchup | `False` |
| Max active runs | `16` |
| Owner | `airflow` |
| Tags | `automation`, `documentation` |
| Task count | `1` |

### Tasks

| Task ID | Operator | Owner | Retries | Trigger Rule | Pool | Downstream |
| --- | --- | --- | --- | --- | --- | --- |
| `build_documentation` | `_PythonDecoratedOperator` | `airflow` | `0` | `all_success` | `default_pool` | None |
