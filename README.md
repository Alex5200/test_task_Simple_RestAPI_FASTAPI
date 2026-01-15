## Описание

**REST API** сервис для работы с базой данных видео. Сервис является
простой оберткой над БД PostgreSQL и предоставляет методы для добавления, получения и
обновления информации о видео.


---

## 🚀 Быстрый старт

### Требования
- Docker и Docker Compose
- Python 3.11+ (для локальной разработки)

### Запуск через Docker Compose

```bash
git clone current-project
cd testtask1401
docker-compose up --build
```

Сервис будет доступен по адресу:  
👉 **http://localhost:8000**

Swagger UI (документация API):  
👉 **http://localhost:8000/docs**

### Локальный запуск (без Docker)
```bash
# Установка зависимостей
pip install -r requirements.txt

uvicorn main:app --reload 
```

---

## 📡 API Endpoints

### 1. `POST /videos` — Создать уведомление

**Запрос:**
```json
{

  "video_path": "string",
  "start_time": "2026-01-14T19:44:15.000Z",
  "duration": "string",
  "camera_number": 1,
  "location": "string",
  "status": "pending"

}
```


**Ответ (201 Created):**
```json
{
  "id": 1,
  "video_path": "string",
  "start_time": "2026-01-14T19:44:15Z",
  "duration": "string",
  "camera_number": 1,
  "location": "string",
  "status": "pending",
  "created_at": "2026-01-14T19:44:16.401555",
  "updated_at": "2026-01-14T19:44:16.401555"
}
```


---

### 2. `GET /videos` — Получить все данные

**Примеры:**
- Все уведомления: `GET /videos`
- По id: `GET /videos/{video_id}`

**Ответ (200 OK):**
```json
[
  {
    "id": 1,
    "video_path": "string",
    "start_time": "2026-01-14T19:11:49.937000Z",
    "duration": "string",
    "camera_number": 1,
    "location": "string",
    "status": "pending",
    "created_at": "2026-01-14T19:12:34.709609",
    "updated_at": "2026-01-14T19:12:34.709609"
  }
]
```
## 🧪 Тестирование

Запуск тестов:
```bash
pytest
```

---

## 🐳 Docker и зависимости

### Файлы
- `Dockerfile` — сборка образа Python-приложения.
- `docker-compose.yml` — запуск сервиса и Redis одной командой.
- `requirements.txt` — зависимости проекта.


---