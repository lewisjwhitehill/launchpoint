from datetime import datetime

from sqlalchemy import Boolean, DateTime, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Creator(Base):
    __tablename__ = "creators"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    school: Mapped[str] = mapped_column(String, index=True)
    sport: Mapped[str] = mapped_column(String, index=True)
    primary_platform: Mapped[str] = mapped_column(String)

    followers_tiktok: Mapped[int] = mapped_column(Integer, default=0)
    followers_instagram: Mapped[int] = mapped_column(Integer, default=0)
    followers_youtube: Mapped[int] = mapped_column(Integer, default=0)

    avg_views: Mapped[float] = mapped_column(Float, default=0.0)
    avg_engagement_rate: Mapped[float] = mapped_column(Float, default=0.0)

    fraud_score: Mapped[float] = mapped_column(Float, default=0.0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )


class Campaign(Base):
    __tablename__ = "campaigns"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    brand_name: Mapped[str] = mapped_column(String, nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)

    target_schools: Mapped[str | None] = mapped_column(String, nullable=True)
    target_sports: Mapped[str | None] = mapped_column(String, nullable=True)

    min_followers: Mapped[int | None] = mapped_column(Integer, nullable=True)
    max_followers: Mapped[int | None] = mapped_column(Integer, nullable=True)

    preferred_platforms: Mapped[str | None] = mapped_column(String, nullable=True)

    weight_school_match: Mapped[float] = mapped_column(Float, default=0.4)
    weight_sport_match: Mapped[float] = mapped_column(Float, default=0.3)
    weight_engagement: Mapped[float] = mapped_column(Float, default=0.2)
    weight_fraud_penalty: Mapped[float] = mapped_column(Float, default=0.1)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
