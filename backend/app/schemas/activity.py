from datetime import date, datetime
from pydantic import BaseModel


class ActivityCreate(BaseModel):
    project_id: str
    name: str
    description: str | None = None
    activity_date: date | None = None
    status: str = "planned"
    location: str | None = None
    beneficiaries_count: int = 0
    conducted_by: str | None = None
    notes: str | None = None


class ActivityUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    activity_date: date | None = None
    status: str | None = None
    location: str | None = None
    beneficiaries_count: int | None = None
    conducted_by: str | None = None
    notes: str | None = None


class ActivityOut(BaseModel):
    id: str
    project_id: str
    name: str
    description: str | None
    activity_date: date | None
    status: str
    location: str | None
    beneficiaries_count: int
    conducted_by: str | None
    notes: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
