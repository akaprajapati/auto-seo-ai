from fastapi import APIRouter

from app.api.v1.auth.routes import router as auth_router
from app.api.v1.users.routes import router as users_router
from app.api.v1.rbac.routes import router as rbac_router

# NEW MODULES
from app.api.v1.projects.routes import router as projects_router
from app.api.v1.audit.routes import router as audit_router
from app.api.v1.content.routes import router as content_router


router = APIRouter()

router.include_router(auth_router)
router.include_router(users_router)
router.include_router(rbac_router)

# AutoSEO
router.include_router(projects_router)
router.include_router(audit_router)
router.include_router(content_router)