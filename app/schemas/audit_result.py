from pydantic import BaseModel


class AuditResultOut(BaseModel):
    id: int
    title: str | None
    meta_description: str | None
    headings: str | None
    content: str | None
    issues: str | None

    class Config:
        from_attributes = True