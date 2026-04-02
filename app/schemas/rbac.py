from pydantic import BaseModel
from typing import List


# -------- ROLE --------

class RoleCreate(BaseModel):
    name: str


class RoleOut(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


# -------- PERMISSION --------

class PermissionCreate(BaseModel):
    name: str


class PermissionOut(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


# -------- ROLE <-> PERMISSION --------

class AssignPermission(BaseModel):
    permission_id: int


class AssignRole(BaseModel):
    role_id: int
