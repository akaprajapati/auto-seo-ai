from app.core.config import config


class Settings:
    # =========================
    # APP
    # =========================
    APP_NAME = config["app"].get("name", "AutoSEO AI")
    HOST = config["app"].get("host", "0.0.0.0")
    PORT = config["app"].get("port", 8000)
    DEBUG = config["app"].get("debug", True)

    # =========================
    # DATABASE
    # =========================
    DATABASE_URL = config["database"].get(
        "url",
        "postgresql://postgres:password@localhost:5432/autoseo"
    )

    # 🔥 BACKWARD COMPATIBILITY (IMPORTANT)
    DB_URL = DATABASE_URL

    # =========================
    # REDIS
    # =========================
    REDIS_URL = config["redis"].get(
        "url",
        "redis://localhost:6379/0"
    )

    # -------------------------
    # SECURITY (FIXED)
    # -------------------------
    JWT_SECRET = config["security"]["secret_key"]
    JWT_ALGORITHM = config["security"]["algorithm"]
    ACCESS_TOKEN_EXPIRE_HOURS = config["security"]["access_token_expire_hours"]

    # =========================
    # CELERY
    # =========================
    CELERY_BROKER_URL = config["celery"].get(
        "broker_url",
        REDIS_URL
    )

    CELERY_RESULT_BACKEND = config["celery"].get(
        "result_backend",
        REDIS_URL
    )

    # =========================
    # AI
    # =========================
    AI_PROVIDER = config["ai"].get("provider", "openai")
    AI_API_KEY = config["ai"].get("api_key", "")
    AI_MODEL = config["ai"].get("model", "gpt-4o-mini")


settings = Settings()