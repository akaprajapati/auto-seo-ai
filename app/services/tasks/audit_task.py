from app.services.celery_app import celery
from app.db.session import SessionLocal
from app.models.audit import Audit
from app.models.audit_result import AuditResult

import requests
from bs4 import BeautifulSoup
import json


@celery.task
def run_audit(project_id: int, domain: str):
    db = SessionLocal()

    try:
        audit = db.query(Audit).filter(Audit.id == project_id).first()

        if not audit:
            return

        # -------------------------
        # UPDATE STATUS
        # -------------------------
        audit.status = "running"
        db.commit()

        # -------------------------
        # FETCH WEBSITE
        # -------------------------
        response = requests.get(domain, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        # -------------------------
        # TITLE
        # -------------------------
        title_tag = soup.title.string if soup.title else ""
        title_issue = "OK"

        if not title_tag or len(title_tag) < 10:
            title_issue = "Title too short or missing"

        # -------------------------
        # META DESCRIPTION
        # -------------------------
        meta = soup.find("meta", attrs={"name": "description"})
        meta_desc = meta["content"] if meta else ""

        meta_issue = "OK"
        if not meta_desc or len(meta_desc) < 50:
            meta_issue = "Meta description too short or missing"

        # -------------------------
        # HEADINGS
        # -------------------------
        h1_tags = soup.find_all("h1")
        headings_issues = []

        if len(h1_tags) == 0:
            headings_issues.append("Missing H1")
        elif len(h1_tags) > 1:
            headings_issues.append("Multiple H1 tags")

        # -------------------------
        # IMAGES
        # -------------------------
        images = soup.find_all("img")
        missing_alt = sum(1 for img in images if not img.get("alt"))

        issues = []

        if missing_alt > 0:
            issues.append(f"{missing_alt} images missing alt tags")

        if len(soup.text) < 500:
            issues.append("Low content length")

        # -------------------------
        # SCORE CALCULATION
        # -------------------------
        score = 100

        if title_issue != "OK":
            score -= 10

        if meta_issue != "OK":
            score -= 10

        if headings_issues:
            score -= 10

        if issues:
            score -= 10

        # -------------------------
        # SAVE RESULT
        # -------------------------
        result = AuditResult(
            audit_id=audit.id,
            title=title_issue,
            meta_description=meta_issue,
            headings=json.dumps(headings_issues),
            content="Basic audit content",
            issues=json.dumps(issues)
        )

        db.add(result)

        audit.status = "completed"
        audit.seo_score = score

        db.commit()

    except Exception as e:
        audit.status = "failed"
        db.commit()
        print("❌ Audit failed:", str(e))

    finally:
        db.close()