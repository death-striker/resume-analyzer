"""User usage tracking model."""
from sqlalchemy import Column, Integer, String, DateTime, func

from app.models.base import Base


class UsageRecord(Base):
    """Track resume analysis usage by IP address."""

    __tablename__ = "usage_records"

    id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(String(45), nullable=False, index=True)
    analyses_count = Column(Integer, default=0, nullable=False)
    last_reset = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
