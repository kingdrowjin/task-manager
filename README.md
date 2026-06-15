# Task Manager — Full-Stack App

A full-stack task manager built to demonstrate clean, production-style code across
the modern web stack.

- **Backend** (`/backend`) — FastAPI + SQLAlchemy + PostgreSQL REST API, Dockerized, with Pytest unit tests.
- **Frontend** (`/frontend`) — Next.js 14 + React UI that consumes the API.

## Quick start
```bash
# 1. Backend
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload      # http://localhost:8000/docs

# 2. Frontend (new terminal)
cd frontend
npm install
npm run dev                        # http://localhost:3000
```

## What it shows
- REST API design (CRUD) with proper status codes and 404 handling
- Separation of concerns (models / schemas / crud / routes)
- Automated tests with an isolated test database
- Docker + docker-compose with Postgres
- A React frontend wired to the backend

## Run the tests
```bash
cd backend && pytest -v
```

— Dhruv Kataria · Full-stack developer (React/Next.js · Node · Python · Docker)
