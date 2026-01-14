from datetime import datetime, timedelta
from sqlalchemy import String, Integer, Interval, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from database import Base, TimestampedMixin


class VideoORM(TimestampedMixin, Base):
    __tablename__ = "fastapi_videos"

    video_path: Mapped[str] = mapped_column(String, nullable=False)
    start_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)  # ✅ timezone=True
    duration: Mapped[str] = mapped_column(String, nullable=False)
    camera_number: Mapped[int] = mapped_column(Integer, nullable=False)
    location: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, default="pending")
