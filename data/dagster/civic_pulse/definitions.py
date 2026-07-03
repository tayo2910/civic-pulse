from dagster import Definitions, EnvVar
from dagster_postgres import PostgresEventLogStorage, PostgresRunStorage
from dagster_dbt import DbtCliResource

from civic_pulse.assets.beneficiaries import beneficiary_assets
from civic_pulse.assets.projects import project_assets
from civic_pulse.assets.indicators import indicator_assets
from civic_pulse.jobs.daily_sync import daily_sync_job
from civic_pulse.resources.s3 import s3_resource

defs = Definitions(
    assets=[*beneficiary_assets, *project_assets, *indicator_assets],
    jobs=[daily_sync_job],
    resources={
        "s3": s3_resource,
        "dbt": DbtCliResource(project_dir="data/dbt"),
    },
)
