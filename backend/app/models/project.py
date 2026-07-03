import uuid
from datetime import datetime, timezone, date

from sqlalchemy import Column, Date, DateTime, String, Text, Numeric
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    code = Column(String(50), unique=True, index=True)
    status = Column(String(50), default="active")
    start_date = Column(Date)
    end_date = Column(Date)
    budget = Column(Numeric(15, 2))
    donor = Column(String(255))
    sector = Column(String(100))
    location = Column(String(255))
    manager_id = Column(UUID(as_uuid=True))
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
