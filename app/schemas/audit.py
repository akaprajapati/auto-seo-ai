from pydantic import BaseModel
from datetime import datetime


class AuditCreate(BaseModel):
    project_id: int


class AuditOut(BaseModel):
    id: int
    project_id: int
    status: str
    seo_score: int | None
    created_at: datetime

    class Config:
        from_attributes = True