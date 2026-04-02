from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime
from datetime import datetime
from app.db.base import Base


class GeneratedContent(Base):
    __tablename__ = "generated_content"

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"))

    type = Column(String(50))  # blog/meta/landing
    input_prompt = Column(Text)
    output_content = Column(Text)

    created_at = Column(DateTime, default=datetime.utcnow)