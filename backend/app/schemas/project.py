from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel


class ProjectCreate(BaseModel):
    name: str
    description: str | None = None
    code: str | None = None
    status: str = "active"
    start_date: date | None = None
    end_date: date | None = None
    budget: Decimal | None = None
    donor: str | None = None
    sector: str | None = None
    location: str | None = None
    manager_id: str | None = None


class ProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    status: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    budget: Decimal | None = None
    donor: str | None = None
    sector: str | None = None
    location: str | None = None
    manager_id: str | None = None


class ProjectOut(BaseModel):
    id: str
    name: str
    description: str | None
    code: str | None
    status: str
    start_date: date | None
    end_date: date | None
    budget: Decimal | None
    donor: str | None
    sector: str | None
    location: str | None
    manager_id: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
