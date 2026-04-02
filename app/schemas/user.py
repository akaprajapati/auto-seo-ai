from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional


# -------- INPUT SCHEMAS --------

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    role_ids: List[int]


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserStatusUpdate(BaseModel):
    is_active: bool


class UserPasswordUpdate(BaseModel):
    new_password: str = Field(min_length=8, max_length=128)


class UserRoleUpdate(BaseModel):
    role_ids: List[int]


# -------- OUTPUT SCHEMAS --------

class RoleOut(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class UserOut(BaseModel):
    id: int
    email: str
    is_active: bool
    roles: List[RoleOut] = []

    class Config:
        from_attributes = True

class UserSelfUpdate(BaseModel):
    email: Optional[EmailStr] = None


class SelfPasswordUpdate(BaseModel):
    old_password: str
    new_password: str