from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base


class Audit(Base):
    __tablename__ = "audits"

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"))

    status = Column(String, default="pending")  # pending, running, completed
    seo_score = Column(Integer)

    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="audits")
    results = relationship("AuditResult", back_populates="audit")
    