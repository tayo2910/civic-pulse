import pandas as pd
from dagster import asset, Output


@asset(group_name="projects")
def raw_projects() -> Output[pd.DataFrame]:
    """Placeholder: load project data from operational DB."""
    df = pd.DataFrame(columns=["id", "name", "status", "start_date", "end_date", "budget", "donor", "sector"])
    return Output(df, metadata={"rows": len(df)})


@asset(group_name="projects")
def project_summary(raw_projects: pd.DataFrame) -> Output[pd.DataFrame]:
    """Aggregate project-level metrics."""
    df = raw_projects.copy()
    if not df.empty:
        df["budget"] = pd.to_numeric(df["budget"], errors="coerce")
    return Output(df, metadata={"total_budget": float(df["budget"].sum()) if not df.empty else 0})
