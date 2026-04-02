from fastapi import APIRouter, Depends
from app.schemas.content import ContentRequest
from app.services.tasks.content_task import generate_content_task

router = APIRouter(prefix="/content", tags=["Content"])


@router.post("/generate")
def generate_content(payload: ContentRequest):
    task = generate_content_task.delay(payload.dict())
    return {"task_id": task.id}