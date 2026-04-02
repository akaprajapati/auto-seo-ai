from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))

    name = Column(String(255))
    domain = Column(String(255))
    description = Column(String(500))

    created_at = Column(DateTime, default=datetime.utcnow)

    audits = relationship("Audit", back_populates="project")