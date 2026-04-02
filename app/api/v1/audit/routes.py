from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import json

from app.db.session import get_db
from app.models.audit import Audit
from app.models.audit_result import AuditResult
from app.models.project import Project
from app.services.tasks.audit_task import run_audit
from app.core.security import get_current_user

router = APIRouter(prefix="/audit", tags=["Audit"])


# -----------------------------
# RUN AUDIT
# -----------------------------
@router.post("/run")
def run_audit_api(
    project_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    # ✅ Validate project
    project = db.query(Project).filter(Project.id == project_id).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # ✅ Create audit entry
    audit = Audit(project_id=project_id, status="pending")
    db.add(audit)
    db.commit()
    db.refresh(audit)

    # ✅ Trigger async task
    run_audit.delay(audit.id, project.domain)

    return {
        "message": "Audit started",
        "audit_id": audit.id,
        "status": "pending"
    }


# -----------------------------
# GET AUDIT RESULT
# -----------------------------
@router.get("/{audit_id}")
def get_audit(
    audit_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    audit = db.query(Audit).filter(Audit.id == audit_id).first()

    if not audit:
        raise HTTPException(status_code=404, detail="Audit not found")

    result = db.query(AuditResult).filter(
        AuditResult.audit_id == audit.id
    ).first()

    return {
        "id": audit.id,
        "status": audit.status,
        "seo_score": audit.seo_score,
        "project_id": audit.project_id,
        "created_at": audit.created_at,

        # 🔥 FULL DETAILS (IMPORTANT)
        "details": {
            "title": result.title if result else None,
            "meta_description": result.meta_description if result else None,
            "headings": json.loads(result.headings) if result else [],
            "issues": json.loads(result.issues) if result else []
        }
    }