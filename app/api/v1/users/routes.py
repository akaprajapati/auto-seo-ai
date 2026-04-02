from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.models.role_permission import RolePermission
from app.models.permission import Permission
from app.core.security import hash_password
from app.core.deps import require_permission
from app.schemas.user import (
    UserCreate,
    UserOut,
    UserStatusUpdate,
    UserPasswordUpdate,
    UserRoleUpdate
)
from app.core.security import get_current_user, verify_password
from app.schemas.user import UserSelfUpdate, SelfPasswordUpdate

router = APIRouter(prefix="/users", tags=["Users"])


# ============================================================
# CREATE USER
# ============================================================

@router.post("", response_model=UserOut)
def create_user(
    payload: UserCreate,
    db: Session = Depends(get_db),
    user=Depends(require_permission("user:create"))
):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    new_user = User(
        email=payload.email,
        password_hash=hash_password(payload.password),
        is_active=True
    )

    db.add(new_user)
    db.flush()

    for role_id in payload.role_ids:
        db.add(UserRole(user_id=new_user.id, role_id=role_id))

    db.commit()
    db.refresh(new_user)

    roles = db.query(Role).join(UserRole).filter(UserRole.user_id == new_user.id).all()

    new_user.roles = roles

    return new_user


@router.get("/me", response_model=UserOut)
def get_my_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    roles = (
        db.query(Role)
        .join(UserRole)
        .filter(UserRole.user_id == current_user.id)
        .all()
    )

    current_user.roles = roles
    return current_user

@router.put("/me")
def update_my_profile(
    payload: UserSelfUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if payload.email:
        existing = db.query(User).filter(
            User.email == payload.email,
            User.id != current_user.id
        ).first()

        if existing:
            raise HTTPException(status_code=400, detail="Email already exists")

        current_user.email = payload.email

    db.commit()

    return {"message": "Profile updated successfully"}

@router.patch("/me/password")
def change_my_password(
    payload: SelfPasswordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not verify_password(payload.old_password, current_user.password_hash):
        raise HTTPException(status_code=400, detail="Old password is incorrect")

    current_user.password_hash = hash_password(payload.new_password)
    db.commit()

    return {"message": "Password changed successfully"}
# ============================================================
# GET ALL USERS
# ============================================================

@router.get("", response_model=list[UserOut])
def get_all_users(
    db: Session = Depends(get_db),
    user=Depends(require_permission("user:view"))
):
    users = db.query(User).all()

    for u in users:
        roles = db.query(Role).join(UserRole).filter(UserRole.user_id == u.id).all()
        u.roles = roles

    return users


# ============================================================
# GET SINGLE USER
# ============================================================

@router.get("/{user_id}", response_model=UserOut)
def get_user_details(
    user_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_permission("user:view"))
):
    u = db.query(User).filter(User.id == user_id).first()

    if not u:
        raise HTTPException(status_code=404, detail="User not found")

    roles = db.query(Role).join(UserRole).filter(UserRole.user_id == u.id).all()
    # u.roles = roles

    return u


# ============================================================
# UPDATE USER ROLES
# ============================================================

@router.put("/{user_id}/roles")
def update_user_roles(
    user_id: int,
    payload: UserRoleUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_permission("user:update"))
):
    db.query(UserRole).filter(UserRole.user_id == user_id).delete()

    for role_id in payload.role_ids:
        db.add(UserRole(user_id=user_id, role_id=role_id))

    db.commit()

    return {"message": "Roles updated"}


# ============================================================
# ACTIVATE / DEACTIVATE USER
# ============================================================

@router.patch("/{user_id}/status")
def update_user_status(
    user_id: int,
    payload: UserStatusUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_permission("user:update"))
):
    u = db.query(User).filter(User.id == user_id).first()

    if not u:
        raise HTTPException(status_code=404, detail="User not found")

    u.is_active = payload.is_active
    db.commit()

    return {"message": "User status updated"}


# ============================================================
# CHANGE PASSWORD
# ============================================================

@router.patch("/{user_id}/password")
def change_user_password(
    user_id: int,
    payload: UserPasswordUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_permission("user:update"))
):
    u = db.query(User).filter(User.id == user_id).first()

    if not u:
        raise HTTPException(status_code=404, detail="User not found")

    u.password_hash = hash_password(payload.new_password)
    db.commit()

    return {"message": "Password updated"}

