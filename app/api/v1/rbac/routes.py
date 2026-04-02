from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.models.role import Role
from app.models.permission import Permission
from app.models.role_permission import RolePermission
from app.models.user_role import UserRole
from app.core.deps import require_permission
from app.schemas.rbac import (
    RoleCreate,
    RoleOut,
    PermissionCreate,
    PermissionOut,
    AssignPermission,
    AssignRole
)

router = APIRouter(prefix="/rbac", tags=["RBAC"])


# ============================================================
# ROLE CRUD
# ============================================================

@router.post("/roles", response_model=RoleOut)
def create_role(
    payload: RoleCreate,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:create_role"))
):
    if db.query(Role).filter(Role.name == payload.name).first():
        raise HTTPException(status_code=400, detail="Role already exists")

    role = Role(name=payload.name)
    db.add(role)
    db.commit()
    db.refresh(role)

    return role


@router.get("/roles", response_model=List[RoleOut])
def get_all_roles(
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:view_role"))
):
    return db.query(Role).all()


@router.delete("/roles/{role_id}")
def delete_role(
    role_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:delete_role"))
):
    role = db.query(Role).filter(Role.id == role_id).first()

    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    db.delete(role)
    db.commit()

    return {"message": "Role deleted"}


# ============================================================
# PERMISSION CRUD
# ============================================================

@router.post("/permissions", response_model=PermissionOut)
def create_permission(
    payload: PermissionCreate,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:create_permission"))
):
    if db.query(Permission).filter(Permission.name == payload.name).first():
        raise HTTPException(status_code=400, detail="Permission already exists")

    permission = Permission(name=payload.name)
    db.add(permission)
    db.commit()
    db.refresh(permission)

    return permission


@router.get("/permissions", response_model=List[PermissionOut])
def get_all_permissions(
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:view_permission"))
):
    return db.query(Permission).all()


@router.delete("/permissions/{permission_id}")
def delete_permission(
    permission_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:delete_permission"))
):
    permission = db.query(Permission).filter(Permission.id == permission_id).first()

    if not permission:
        raise HTTPException(status_code=404, detail="Permission not found")

    db.delete(permission)
    db.commit()

    return {"message": "Permission deleted"}


# ============================================================
# ROLE <-> PERMISSION
# ============================================================

@router.post("/roles/{role_id}/permissions")
def assign_permission_to_role(
    role_id: int,
    payload: AssignPermission,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:assign_permission"))
):
    exists = db.query(RolePermission).filter(
        RolePermission.role_id == role_id,
        RolePermission.permission_id == payload.permission_id
    ).first()

    if exists:
        raise HTTPException(status_code=400, detail="Already assigned")

    db.add(RolePermission(role_id=role_id, permission_id=payload.permission_id))
    db.commit()

    return {"message": "Permission assigned to role"}


@router.delete("/roles/{role_id}/permissions/{permission_id}")
def remove_permission_from_role(
    role_id: int,
    permission_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:remove_permission"))
):
    mapping = db.query(RolePermission).filter(
        RolePermission.role_id == role_id,
        RolePermission.permission_id == permission_id
    ).first()

    if not mapping:
        raise HTTPException(status_code=404, detail="Mapping not found")

    db.delete(mapping)
    db.commit()

    return {"message": "Permission removed from role"}


@router.get("/roles/{role_id}/permissions", response_model=List[PermissionOut])
def get_role_permissions(
    role_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:view_role_permission"))
):
    return (
        db.query(Permission)
        .join(RolePermission)
        .filter(RolePermission.role_id == role_id)
        .all()
    )


# ============================================================
# USER <-> ROLE
# ============================================================

@router.post("/users/{user_id}/roles")
def assign_role_to_user(
    user_id: int,
    payload: AssignRole,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:assign_role"))
):
    exists = db.query(UserRole).filter(
        UserRole.user_id == user_id,
        UserRole.role_id == payload.role_id
    ).first()

    if exists:
        raise HTTPException(status_code=400, detail="Already assigned")

    db.add(UserRole(user_id=user_id, role_id=payload.role_id))
    db.commit()

    return {"message": "Role assigned to user"}


@router.delete("/users/{user_id}/roles/{role_id}")
def remove_role_from_user(
    user_id: int,
    role_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:remove_role"))
):
    mapping = db.query(UserRole).filter(
        UserRole.user_id == user_id,
        UserRole.role_id == role_id
    ).first()

    if not mapping:
        raise HTTPException(status_code=404, detail="Mapping not found")

    db.delete(mapping)
    db.commit()

    return {"message": "Role removed from user"}


@router.get("/users/{user_id}/roles", response_model=List[RoleOut])
def get_user_roles(
    user_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_permission("rbac:view_user_role"))
):
    return (
        db.query(Role)
        .join(UserRole)
        .filter(UserRole.user_id == user_id)
        .all()
    )
