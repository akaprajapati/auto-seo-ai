from pydantic import BaseModel
from datetime import datetime


class ContentRequest(BaseModel):
    project_id: int
    prompt: str
    type: str


class ContentOut(BaseModel):
    id: int
    type: str
    output_content: str
    created_at: datetime

    class Config:
        from_attributes = True