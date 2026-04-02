from app.services.celery_app import celery
from app.db.session import SessionLocal
from app.models.generated_content import GeneratedContent
from app.core.settings import settings


@celery.task(bind=True)
def generate_content_task(self, payload: dict):
    db = SessionLocal()

    try:
        project_id = payload.get("project_id")
        prompt = payload.get("prompt")
        content_type = payload.get("type")

        # 🔥 Dummy AI (replace later with OpenAI)
        generated_text = f"Generated {content_type} for: {prompt}"

        content = GeneratedContent(
            project_id=project_id,
            type=content_type,
            input_prompt=prompt,
            output_content=generated_text
        )

        db.add(content)
        db.commit()

        return {
            "status": "completed",
            "content_id": content.id
        }

    except Exception as e:
        db.rollback()
        raise e

    finally:
        db.close()