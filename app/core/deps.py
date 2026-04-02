from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.models.user_role import UserRole
from app.models.role_permission import RolePermission
from app.models.permission import Permission
from app.core.security import get_current_user


def require_permission(permission_name: str):

    def checker(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ):

        roles = db.query(UserRole).filter(
            UserRole.user_id == current_user.id
        ).all()

        role_ids = [r.role_id for r in roles]

        if not role_ids:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No roles assigned"
            )

        permissions = (
            db.query(Permission.name)
            .join(RolePermission, Permission.id == RolePermission.permission_id)
            .filter(RolePermission.role_id.in_(role_ids))
            .all()
        )

        permission_names = [p[0] for p in permissions]

        if permission_name not in permission_names:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )

        return current_user

    return checker
