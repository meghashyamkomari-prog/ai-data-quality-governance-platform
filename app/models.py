from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, Float, DateTime

from app.database import Base


class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True, index=True)

    dataset = Column(String, nullable=False)

    total_records = Column(Integer, nullable=False)

    quality_score = Column(Float, nullable=False)

    overall_status = Column(String, nullable=False)

    total_issues = Column(Integer, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )