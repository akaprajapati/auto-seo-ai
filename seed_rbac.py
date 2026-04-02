from app.db.session import SessionLocal
from app.models.role import Role
from app.models.permission import Permission
from app.models.role_permission import RolePermission
from app.models.user import User
from app.models.user_role import UserRole

db = SessionLocal()

try:
    print("🚀 Seeding RBAC...")

    # -------------------------
    # 1. PERMISSIONS
    # -------------------------
    permissions_list = [
        "user:create",
        "user:view",
        "user:update",
        "user:delete",

        "project:create",
        "project:view",

        "audit:run",
        "audit:view",

        "content:generate",
        "content:view",
    ]

    permissions_map = {}

    for name in permissions_list:
        perm = db.query(Permission).filter_by(name=name).first()
        if not perm:
            perm = Permission(name=name)
            db.add(perm)
            db.commit()
            db.refresh(perm)

        permissions_map[name] = perm

    print("✅ Permissions ready")

    # -------------------------
    # 2. ROLES
    # -------------------------
    roles_data = {
        "admin": permissions_list,
        "user": [
            "project:create",
            "project:view",
            "audit:run",
            "audit:view",
            "content:generate",
            "content:view",
        ]
    }

    role_map = {}

    for role_name, perms in roles_data.items():
        role = db.query(Role).filter_by(name=role_name).first()

        if not role:
            role = Role(name=role_name)
            db.add(role)
            db.commit()
            db.refresh(role)

        role_map[role_name] = role

        # -------------------------
        # 3. ROLE → PERMISSIONS
        # -------------------------
        for perm_name in perms:
            perm = permissions_map[perm_name]

            exists = db.query(RolePermission).filter_by(
                role_id=role.id,
                permission_id=perm.id
            ).first()

            if not exists:
                db.add(RolePermission(
                    role_id=role.id,
                    permission_id=perm.id
                ))

        db.commit()

    print("✅ Roles mapped to permissions")

    # -------------------------
    # 4. ASSIGN ADMIN TO USER
    # -------------------------
    user = db.query(User).filter_by(email="admin@test.com").first()

    if user:
        admin_role = role_map["admin"]

        exists = db.query(UserRole).filter_by(
            user_id=user.id,
            role_id=admin_role.id
        ).first()

        if not exists:
            db.add(UserRole(
                user_id=user.id,
                role_id=admin_role.id
            ))
            db.commit()

        print("✅ Admin role assigned to user")

    else:
        print("❌ User not found")

    print("🎉 RBAC seeding completed!")

finally:
    db.close()