# Airflow Pipeline Runbook

Pipelines are monitored using task status, SLA misses, retry counts, and execution duration. Operators should investigate repeated retries, missing upstream data, and slow-running Spark jobs. Alerts should include DAG name, task id, execution date, error summary, and link to logs.
