from fastapi import FastAPI, Depends
from models.video import VideoCreate

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
@app.post("videos")
async def create_video(params: VideoCreate = Depends()):
    return {"message": "Hello World"}