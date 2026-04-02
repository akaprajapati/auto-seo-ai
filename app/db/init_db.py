from app.db.session import engine
from app.db.base import Base

# Import all models so SQLAlchemy knows them
from app.models.user import User
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.models.permission import Permission
from app.models.role_permission import RolePermission

def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
