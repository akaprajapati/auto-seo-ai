from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  
from app.api.v1.router import router as v1_router
from app.core.settings import settings
from app.db.session import engine
from app.db.base import Base

# import models so SQLAlchemy knows them
from app.models.user import User

app = FastAPI(title=settings.APP_NAME)

# ✅ ADD CORS MIDDLEWARE HERE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ⚠ For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

app.include_router(v1_router, prefix="/api/v1")
