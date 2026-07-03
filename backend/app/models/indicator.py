import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, String, Text, Numeric, JSON
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class Indicator(Base):
    __tablename__ = "indicators"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    target_value = Column(Numeric(15, 2))
    actual_value = Column(Numeric(15, 2))
    unit = Column(String(50))
    frequency = Column(String(50), default="quarterly")
    data_source = Column(String(255))
    disaggregation = Column(JSON, default=dict)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
