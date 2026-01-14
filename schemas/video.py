from pydantic import BaseModel, Field
from datetime import datetime

class VideoCreate(BaseModel):
    video_path: str
    start_time: datetime
    duration: str
    camera_number: int = Field(ge=1)
    location: str
    status: str = "pending"

class VideoRead(BaseModel):
    id: int
    video_path: str
    start_time: datetime
    duration: str
    camera_number: int
    location: str
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
