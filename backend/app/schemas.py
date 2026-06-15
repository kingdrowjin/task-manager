"""Pydantic schemas — define what data comes in and goes out of the API."""
from pydantic import BaseModel, ConfigDict


class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None


class TaskOut(BaseModel):
    id: int
    title: str
    done: bool

    model_config = ConfigDict(from_attributes=True)
