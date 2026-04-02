from pydantic import BaseModel
from typing import Any


class ApiResponse(BaseModel):
    success: bool
    message: str | None = None
    data: Any | None = None
