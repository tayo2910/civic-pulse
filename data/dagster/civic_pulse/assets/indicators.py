import pandas as pd
from dagster import asset, Output


@asset(group_name="indicators")
def raw_indicators() -> Output[pd.DataFrame]:
    df = pd.DataFrame(columns=["id", "project_id", "name", "target_value", "actual_value", "unit", "frequency"])
    return Output(df, metadata={"rows": len(df)})


@asset(group_name="indicators")
def indicator_achievement(raw_indicators: pd.DataFrame) -> Output[pd.DataFrame]:
    df = raw_indicators.copy()
    if not df.empty:
        df["achievement_pct"] = (df["actual_value"] / df["target_value"] * 100).round(1)
    return Output(df, metadata={"avg_achievement": float(df["achievement_pct"].mean()) if not df.empty else 0})
