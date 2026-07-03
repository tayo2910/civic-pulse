import pandas as pd
from dagster import asset, AssetIn, Output, MetadataValue


@asset(group_name="beneficiaries")
def raw_beneficiaries() -> Output[pd.DataFrame]:
    """Placeholder: load raw beneficiary data from S3/API."""
    df = pd.DataFrame(columns=["id", "full_name", "date_of_birth", "gender", "location", "status", "registration_date"])
    return Output(
        df,
        metadata={"rows": len(df), "source": "s3://civicpulse-uploads/beneficiaries/"},
    )


@asset(group_name="beneficiaries", ins={"raw": AssetIn("raw_beneficiaries")})
def cleaned_beneficiaries(raw: pd.DataFrame) -> Output[pd.DataFrame]:
    """Clean and normalize beneficiary data."""
    df = raw.copy()
    if not df.empty:
        df["gender"] = df["gender"].str.lower().str.strip()
        df["full_name"] = df["full_name"].str.strip()
    return Output(
        df,
        metadata={"rows": len(df), "null_names": int(df["full_name"].isna().sum())},
    )
