import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_video(client: AsyncClient, sample_video_data):
    response = await client.post("/videos", json=sample_video_data)

    assert response.status_code == 201
    data = response.json()
    print(data)
    assert data["video_path"] == sample_video_data["video_path"]
    assert data["camera_number"] == 1
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_list_videos_empty(client: AsyncClient):
    """Тест получения пустого списка"""
    response = await client.get("/videos")

    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.asyncio
async def test_list_videos(client: AsyncClient, sample_video_data):
    """Тест получения списка видео"""
    # Создать видео
    await client.post("/videos", json=sample_video_data)

    # Получить список
    response = await client.get("/videos")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["video_path"] == sample_video_data["video_path"]


@pytest.mark.asyncio
async def test_get_video(client: AsyncClient, sample_video_data):
    """Тест получения одного видео"""
    # Создать видео
    create_response = await client.post("/videos", json=sample_video_data)
    video_id = create_response.json()["id"]

    # Получить по ID
    response = await client.get(f"/videos/{video_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == video_id
    assert data["location"] == "Entrance"


@pytest.mark.asyncio
async def test_get_video_not_found(client: AsyncClient):
    """Тест получения несуществующего видео"""
    response = await client.get("/videos/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Video not found"


@pytest.mark.asyncio
async def test_delete_video(client: AsyncClient, sample_video_data):
    """Тест удаления видео"""
    # Создать видео
    create_response = await client.post("/videos", json=sample_video_data)
    video_id = create_response.json()["id"]

    # Удалить
    response = await client.delete(f"/videos/{video_id}")

    assert response.status_code == 204

    # Проверить, что удалено
    get_response = await client.get(f"/videos/{video_id}")
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_delete_video_not_found(client: AsyncClient):
    """Тест удаления несуществующего видео"""
    response = await client.delete("/videos/999")

    assert response.status_code == 404


@pytest.mark.asyncio
async def test_create_video_validation_error(client: AsyncClient):
    """Тест валидации при создании"""
    invalid_data = {
        "video_path": "/test.mp4",
        "start_time": "invalid-date",
        "duration": "3 hours",
        "camera_number": -1,  # Должно быть >= 1
        "location": "Test"
    }

    response = await client.post("/videos", json=invalid_data)

    assert response.status_code == 422  # Validation error
