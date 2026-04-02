from pydantic import BaseModel
from datetime import datetime


class ProjectCreate(BaseModel):
    name: str
    domain: str
    description: str


class ProjectOut(BaseModel):
    id: int
    name: str
    domain: str
    description: str
    created_at: datetime

    class Config:
        from_attributes = True