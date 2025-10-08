# 🎬 Cinema Booking API

A production-ready **FastAPI + PostgreSQL** back-end for a cinema seat booking system.  
Uses **async SQLAlchemy**, **Alembic migrations**, and **Docker Compose**.

## 🚀 Features

- **Rooms** — manage cinema rooms with seat layout (rows × seats per row).
- **Movies** — create and list movies.
- **Shows (Sessions)** — schedule movies in rooms at specific times.
- **Seat Map** — view available/booked seats for each show.
- **Booking** — safely reserve seats (with unique constraints & transactions).
- **OpenAPI Docs** — interactive API documentation at `/docs`.

## 🏗️ Project Structure

```
cinema-booking/
├─ alembic/               # DB migrations
│  ├─ env.py
│  └─ versions/
├─ cinema/
│  ├─ api/                # FastAPI routers
│  ├─ models/             # SQLAlchemy ORM models
│  ├─ schemas/            # Pydantic request/response models
│  └─ services/           # Business logic (e.g., seeding seats)
├─ db.py                  # Async SQLAlchemy engine/session
├─ config.py              # App & DB settings
├─ main.py                # FastAPI entrypoint
├─ requirements.txt
├─ Dockerfile
├─ docker-compose.yml
└─ README.md
```

## ⚡ Quickstart with Docker

```bash
cd cinema-booking
cp .env.example .env
docker compose up --build
```

App will be available at:
- API Docs → [http://localhost:8000/docs](http://localhost:8000/docs)
- Health check → [http://localhost:8000/health](http://localhost:8000/health)

## 🧑‍💻 Local Dev (no Docker)

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
alembic upgrade head           # Run DB migrations
uvicorn main:app --reload
```

## 🛠️ Key Alembic Commands

```bash
alembic revision --autogenerate -m "init schema"
alembic upgrade head
alembic downgrade -1
```

## 🔌 Example API calls

```bash
# Create room
curl -X POST http://localhost:8000/rooms  -H "Content-Type: application/json"  -d '{"name":"Red Room","rows":10,"seats_per_row":8}'

# Create movie
curl -X POST http://localhost:8000/movies  -H "Content-Type: application/json"  -d '{"title":"Interstellar","poster_url":"https://example.com/poster.jpg","duration_min":169}'

# Create show
curl -X POST http://localhost:8000/shows  -H "Content-Type: application/json"  -d '{"room_id":1,"movie_id":1,"starts_at":"2030-01-01T19:00:00+00:00"}'

# Get seat map
curl http://localhost:8000/shows/1/seats

# Book seat
curl -X POST http://localhost:8000/bookings/shows/1  -H "Content-Type: application/json"  -d '{"row":3,"number":5,"customer_name":"Alice"}'
```


## 📦 Tech Stack

- FastAPI
- SQLAlchemy 2.x (async)
- Alembic
- PostgreSQL
- Docker & Docker Compose
