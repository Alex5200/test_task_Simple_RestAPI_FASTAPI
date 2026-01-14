from pydantic import BaseModel, PositiveInt
import  datetime

class VideoCreate(BaseModel):
    video_id: str
    start_time: datetime.datetime
    duration: datetime.timedelta
    camera_number: PositiveInt
    location: str

class VideoGet(BaseModel):
    status: list[str]
    camera_number: list[int]
    location: list[str]
    start_time_from: datetime.datetime
    start_time_to: datetime.datetime
