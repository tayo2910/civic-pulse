from datetime import date, datetime
from pydantic import BaseModel


class AssessmentCreate(BaseModel):
    beneficiary_id: str
    assessment_type: str
    assessment_date: date | None = None
    responses: dict = {}
    score: str | None = None
    conducted_by: str | None = None
    notes: str | None = None


class AssessmentUpdate(BaseModel):
    assessment_type: str | None = None
    assessment_date: date | None = None
    responses: dict | None = None
    score: str | None = None
    conducted_by: str | None = None
    notes: str | None = None


class AssessmentOut(BaseModel):
    id: str
    beneficiary_id: str
    assessment_type: str
    assessment_date: date
    responses: dict
    score: str | None
    conducted_by: str | None
    notes: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
