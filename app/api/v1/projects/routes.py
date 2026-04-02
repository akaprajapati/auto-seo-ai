from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.project import Project
from app.schemas.project import ProjectCreate
from app.core.deps import require_permission
from app.core.security import get_current_user

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("")
def create_project(
    payload: ProjectCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    project = Project(
        user_id=current_user.id,
        name=payload.name,
        domain=payload.domain,
        description=payload.description
    )

    db.add(project)
    db.commit()
    db.refresh(project)

    return project