import sys
import os
from pathlib import Path

# ✅ SQLite для тестов (не нужен Postgres!)
os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///:memory:"

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

import pytest
import asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from main import app
from database import Base, get_db

# In-memory SQLite
test_engine = create_async_engine(
    "sqlite+aiosqlite:///:memory:",
    echo=False
)
TestSessionLocal = async_sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False
)


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def db_session():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with TestSessionLocal() as session:
        yield session

    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def client(db_session):
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://test"
    ) as ac:
        yield ac

    app.dependency_overrides.clear()


@pytest.fixture
def sample_video_data():
    return {
        "video_path": "/videos/test.mp4",
        "start_time": "2026-01-14T19:00:00",
        "duration": "3 hours",
        "camera_number": 1,
        "location": "Entrance",
        "status": "pending"
    }
