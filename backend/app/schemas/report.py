from datetime import datetime
from pydantic import BaseModel


class ReportCreate(BaseModel):
    title: str
    type: str
    project_id: str | None = None
    parameters: dict = {}
    status: str = "draft"


class ReportUpdate(BaseModel):
    title: str | None = None
    type: str | None = None
    parameters: dict | None = None
    file_url: str | None = None
    status: str | None = None


class ReportOut(BaseModel):
    id: str
    title: str
    type: str
    project_id: str | None
    parameters: dict
    file_url: str | None
    status: str
    generated_by: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
