from contextlib import asynccontextmanager
from typing import List
import asyncio

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import OperationalError

from database import init_db, get_db, engine
from schemas.video import VideoCreate, VideoRead
import crud

async def startup_db():
    max_retries = 10
    for i in range(max_retries):
        try:
            await init_db()
            print("✅ БД инициализирована")
            return
        except OperationalError as e:
            if i == max_retries - 1:
                print(f"❌ Не удалось подключиться к БД после {max_retries} попыток: {e}")
                raise
            await asyncio.sleep(1)
            print(f"⏳ Попытка {i+1}{max_retries} подключения к БД...")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await startup_db()
    yield
    await engine.dispose()

app = FastAPI(
    title="Service to database videos",
    description="""Сервис является
простой оберткой над БД PostgreSQL и предоставляет методы для добавления, получения и
обновления информации о видео.""",
    lifespan=lifespan
)


@app.post("/videos", response_model=VideoRead, status_code=status.HTTP_201_CREATED)
async def create_video_endpoint(
    payload: VideoCreate,
    db: AsyncSession = Depends(get_db),
):
    return await crud.create_video(db, payload)

@app.get("/videos", response_model=List[VideoRead])
async def list_videos_endpoint(
    db: AsyncSession = Depends(get_db),
):
    return await crud.list_videos(db)

@app.get("/videos/{video_id}", response_model=VideoRead)
async def get_video_endpoint(
    video_id: int,
    db: AsyncSession = Depends(get_db),
):
    video = await crud.get_video(db, video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
    return video

@app.delete("/videos/{video_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_video_endpoint(
    video_id: int,
    db: AsyncSession = Depends(get_db),
):
    ok = await crud.delete_video(db, video_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Video not found")