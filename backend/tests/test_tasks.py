"""Unit/API tests. Uses a separate in-memory SQLite DB so real data is untouched."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

# A fresh in-memory database just for tests.
engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def reset_db():
    """Recreate tables before each test so tests don't affect each other."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_create_and_list_task():
    res = client.post("/tasks", json={"title": "Buy milk"})
    assert res.status_code == 201
    assert res.json()["title"] == "Buy milk"
    assert res.json()["done"] is False

    tasks = client.get("/tasks").json()
    assert len(tasks) == 1


def test_mark_task_done():
    task_id = client.post("/tasks", json={"title": "Walk"}).json()["id"]
    res = client.patch(f"/tasks/{task_id}", json={"done": True})
    assert res.status_code == 200
    assert res.json()["done"] is True


def test_delete_task():
    task_id = client.post("/tasks", json={"title": "Old task"}).json()["id"]
    assert client.delete(f"/tasks/{task_id}").status_code == 204
    assert client.get("/tasks").json() == []


def test_update_missing_task_returns_404():
    assert client.patch("/tasks/999", json={"done": True}).status_code == 404
