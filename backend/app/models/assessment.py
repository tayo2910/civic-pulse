import uuid
from datetime import datetime, timezone, date

from sqlalchemy import Column, Date, DateTime, String, Text, JSON
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class Assessment(Base):
    __tablename__ = "assessments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    beneficiary_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    assessment_type = Column(String(100), nullable=False)
    assessment_date = Column(Date, default=date.today)
    responses = Column(JSON, default=dict)
    score = Column(String(50))
    conducted_by = Column(UUID(as_uuid=True))
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
