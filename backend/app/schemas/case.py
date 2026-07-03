from datetime import datetime
from pydantic import BaseModel


class CaseCreate(BaseModel):
    beneficiary_id: str
    case_type: str
    priority: str = "medium"
    status: str = "open"
    description: str | None = None
    assigned_to: str | None = None
    resolution: str | None = None


class CaseUpdate(BaseModel):
    case_type: str | None = None
    priority: str | None = None
    status: str | None = None
    description: str | None = None
    assigned_to: str | None = None
    resolution: str | None = None


class CaseOut(BaseModel):
    id: str
    beneficiary_id: str
    case_type: str
    priority: str
    status: str
    description: str | None
    assigned_to: str | None
    resolution: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
