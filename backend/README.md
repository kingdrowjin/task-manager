# Task Manager API

A small, tested REST API for managing tasks. Built with **FastAPI**, **SQLAlchemy**,
and **PostgreSQL**, fully Dockerized and covered by unit tests.

## Tech stack
- Python 3.12 · FastAPI · SQLAlchemy 2.0
- PostgreSQL (SQLite for local/dev)
- Pytest for tests · Docker + docker-compose

## Run locally (no Docker)
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://localhost:8000/docs for interactive API docs.

## Run with Docker (Postgres)
```bash
docker compose up --build
```

## Run the tests
```bash
pip install -r requirements.txt
pytest -v
```

## API endpoints
| Method | Path | What it does |
|--------|------|--------------|
| GET | `/tasks` | List all tasks |
| POST | `/tasks` | Create a task `{ "title": "..." }` |
| PATCH | `/tasks/{id}` | Update title or mark done |
| DELETE | `/tasks/{id}` | Delete a task |
| GET | `/health` | Health check |
