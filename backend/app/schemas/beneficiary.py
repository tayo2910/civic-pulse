from datetime import date, datetime
from pydantic import BaseModel


class BeneficiaryCreate(BaseModel):
    external_id: str | None = None
    full_name: str
    date_of_birth: date | None = None
    gender: str | None = None
    phone: str | None = None
    email: str | None = None
    address: str | None = None
    location: str | None = None
    registration_date: date | None = None
    status: str = "active"
    notes: str | None = None


class BeneficiaryUpdate(BaseModel):
    full_name: str | None = None
    date_of_birth: date | None = None
    gender: str | None = None
    phone: str | None = None
    email: str | None = None
    address: str | None = None
    location: str | None = None
    status: str | None = None
    notes: str | None = None


class BeneficiaryOut(BaseModel):
    id: str
    external_id: str | None
    full_name: str
    date_of_birth: date | None
    gender: str | None
    phone: str | None
    email: str | None
    address: str | None
    location: str | None
    registration_date: date | None
    status: str
    notes: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
