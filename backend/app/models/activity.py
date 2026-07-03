import uuid
from datetime import datetime, timezone, date

from sqlalchemy import Column, Date, DateTime, String, Text, Integer
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class Activity(Base):
    __tablename__ = "activities"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    activity_date = Column(Date)
    status = Column(String(50), default="planned")
    location = Column(String(255))
    beneficiaries_count = Column(Integer, default=0)
    conducted_by = Column(UUID(as_uuid=True))
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
