from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel


class IndicatorCreate(BaseModel):
    project_id: str
    name: str
    description: str | None = None
    target_value: Decimal | None = None
    actual_value: Decimal | None = None
    unit: str | None = None
    frequency: str = "quarterly"
    data_source: str | None = None
    disaggregation: dict = {}


class IndicatorUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    target_value: Decimal | None = None
    actual_value: Decimal | None = None
    unit: str | None = None
    frequency: str | None = None
    data_source: str | None = None
    disaggregation: dict | None = None


class IndicatorOut(BaseModel):
    id: str
    project_id: str
    name: str
    description: str | None
    target_value: Decimal | None
    actual_value: Decimal | None
    unit: str | None
    frequency: str
    data_source: str | None
    disaggregation: dict
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
