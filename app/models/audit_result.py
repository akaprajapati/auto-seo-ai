from sqlalchemy import Column, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.db.base import Base


class AuditResult(Base):
    __tablename__ = "audit_results"

    id = Column(Integer, primary_key=True)
    audit_id = Column(Integer, ForeignKey("audits.id", ondelete="CASCADE"))

    title = Column(Text)
    meta_description = Column(Text)
    headings = Column(Text)
    content = Column(Text)
    issues = Column(Text)

    # 🔥 THIS LINE WAS MISSING
    audit = relationship("Audit", back_populates="results")