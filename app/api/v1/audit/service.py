import json
from app.models.audit import Audit
from app.models.audit_result import AuditResult


def get_audit(db, audit_id: int):
    audit = db.query(Audit).filter(Audit.id == audit_id).first()

    if not audit:
        return None

    result = db.query(AuditResult).filter(
        AuditResult.audit_id == audit.id
    ).first()

    return {
        "id": audit.id,
        "status": audit.status,
        "seo_score": audit.seo_score,
        "project_id": audit.project_id,
        "created_at": audit.created_at,

        # 🔥 ADD THIS
        "details": {
            "title": result.title if result else None,
            "meta_description": result.meta_description if result else None,
            "headings": json.loads(result.headings) if result else [],
            "issues": json.loads(result.issues) if result else []
        }
    }