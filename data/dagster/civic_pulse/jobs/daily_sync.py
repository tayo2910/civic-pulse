from dagster import job
from dagster_dbt import DbtCliResource, dbt_assets


@job
def daily_sync_job():
    pass
