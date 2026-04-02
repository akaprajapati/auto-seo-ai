from celery import Celery
from app.core.settings import settings

celery = Celery(
    "autoseo",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
)

import app.services.tasks.audit_task