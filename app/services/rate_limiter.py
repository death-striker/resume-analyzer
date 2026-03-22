"""Rate limiting and usage tracking service."""
from datetime import datetime, timedelta
from typing import Tuple

from sqlalchemy.orm import Session

from app.models import usage_record as models

FREE_TIER_LIMIT = 2
RESET_HOURS = 24


class RateLimiter:
    """IP-based rate limiter with daily reset."""

    @staticmethod
    def is_allowed(db: Session, ip_address: str) -> Tuple[bool, int]:
        """
        Check if IP is allowed to analyze. Returns (allowed, remaining_analyses).
        """
        record = RateLimiter._get_or_create_record(db, ip_address)
        
        if RateLimiter._should_reset(record):
            record.analyses_count = 0
            record.last_reset = datetime.utcnow()
            db.commit()
            db.refresh(record)

        remaining = FREE_TIER_LIMIT - record.analyses_count
        is_allowed = record.analyses_count < FREE_TIER_LIMIT
        
        return is_allowed, max(0, remaining)

    @staticmethod
    def increment(db: Session, ip_address: str) -> None:
        """Increment usage counter for IP."""
        record = RateLimiter._get_or_create_record(db, ip_address)
        
        if RateLimiter._should_reset(record):
            record.analyses_count = 0
            record.last_reset = datetime.utcnow()

        record.analyses_count += 1
        db.commit()

    @staticmethod
    def _get_or_create_record(
        db: Session, ip_address: str
    ) -> models.UsageRecord:
        """Get existing record or create new one."""
        record = (
            db.query(models.UsageRecord)
            .filter(models.UsageRecord.ip_address == ip_address)
            .first()
        )
        
        if not record:
            record = models.UsageRecord(ip_address=ip_address)
            db.add(record)
            db.commit()
            db.refresh(record)
        
        return record

    @staticmethod
    def _should_reset(record: models.UsageRecord) -> bool:
        """Check if usage counter should reset (24 hours passed)."""
        elapsed = datetime.utcnow() - record.last_reset.replace(tzinfo=None)
        return elapsed >= timedelta(hours=RESET_HOURS)

    @staticmethod
    def get_usage(db: Session, ip_address: str) -> dict:
        """Get current usage stats for IP."""
        record = RateLimiter._get_or_create_record(db, ip_address)
        
        if RateLimiter._should_reset(record):
            record.analyses_count = 0
            record.last_reset = datetime.utcnow()
            db.commit()
            db.refresh(record)

        reset_at = record.last_reset + timedelta(hours=RESET_HOURS)
        remaining = max(0, FREE_TIER_LIMIT - record.analyses_count)
        
        return {
            "limit": FREE_TIER_LIMIT,
            "used": record.analyses_count,
            "remaining": remaining,
            "reset_at": reset_at.isoformat(),
        }
