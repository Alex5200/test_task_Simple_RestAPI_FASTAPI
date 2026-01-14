from typing import List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.video import VideoORM
from schemas.video import VideoCreate, VideoRead

async def create_video(db: AsyncSession, data: VideoCreate) -> VideoORM:
    db_video = VideoORM(
        video_path=data.video_path,
        start_time=data.start_time,
        duration=str(data.duration) if data.duration else None,
        camera_number=data.camera_number,
        location=data.location,
        status=data.status,
    )
    db.add(db_video)
    await db.commit()
    await db.refresh(db_video)

    return db_video

async def list_videos(db: AsyncSession) -> List[VideoRead]:
    result = await db.execute(select(VideoORM))
    videos = result.scalars().all()
    return [VideoRead.model_validate(v) for v in videos]

async def get_video(db: AsyncSession, video_id: int) -> VideoORM | None:
    return await db.get(VideoORM, video_id)

async def delete_video(db: AsyncSession, video_id: int) -> bool:
    video = await db.get(VideoORM, video_id)
    if not video:
        return False
    await db.delete(video)
    await db.commit()
    return True
