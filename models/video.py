from pydantic import BaseModel, PositiveInt, BeforeValidator
from typing import List, Annotated
from pathlib import Path
import  datetime

ALLOWED_EXTENSIONS: List[str] = ['.mp4']

def validate_file_path(cls, v: Path):
    if not v.suffix.lower() in ALLOWED_EXTENSIONS:
        raise ValueError(f'Недопустимое расширение: {v.suffix}')
    if not v.exists():
        raise ValueError('Файл не найден')
    return v

class VideoCreate(BaseModel):
    video_id: Annotated[str, BeforeValidator(validate_file_path)]
    start_time: datetime.datetime | None = None
    end_time: datetime.datetime | None = None
    duration: datetime.timedelta | None = None
    camera_number: PositiveInt | None = None
    location: str | None = None

class VideoGet(BaseModel):
    status: List[str]
    camera_number: List[int]
    location: List[str]
    start_time_from: datetime.datetime
    start_time_to: datetime.datetime
