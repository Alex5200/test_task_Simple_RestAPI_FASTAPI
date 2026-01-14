from fastapi import FastAPI, Depends, Form, Query
from models.video import VideoCreate, VideoGet
import  datetime
from typing import Optional, List
app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
@app.post("/videos")
async def create_video(params: VideoCreate):
    return {
        "video_path": str(params.video_path),
        "camera_number": params.camera_number,
        "message": "Video created"
    }

def get_pagination_video(
    status: List[str] = Query([]),
    camera_number: List[int] = Query([]),
    location: List[str] = Query([]),
    start_time_from: datetime.datetime = Query(...),
    start_time_to: datetime.datetime = Query(...)
) -> VideoGet:
    return VideoGet(
        status=status,
        camera_number=camera_number,
        location=location,
        start_time_from=start_time_from,
        start_time_to=start_time_to
    )

@app.get("/videos")
async def get_videos(params: VideoGet = Depends(get_pagination_video)):
    # Логика выборки по params
    return {"filtered_videos": []}