import uvicorn
import multiprocessing
import subprocess
import time
import sys
from app.core.settings import settings
from app.core.logging import logger


def start_api():
    logger.info("Starting FastAPI...")
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )


def start_celery():
    logger.info("Starting Celery worker...")
    command = [
        sys.executable,
        "-m",
        "celery",
        "-A",
        "app.services.celery_app",
        "worker",
        "--loglevel=info",
        "--pool=solo"  # Windows safe
    ]
    subprocess.run(command)


def check_redis():
    import redis
    try:
        r = redis.from_url(settings.REDIS_URL)
        r.ping()
        logger.info("Redis connected ✅")
    except Exception as e:
        logger.error(f"Redis error ❌ {e}")


if __name__ == "__main__":
    logger.info("🚀 Starting AutoSEO AI...")

    check_redis()

    api = multiprocessing.Process(target=start_api)
    celery = multiprocessing.Process(target=start_celery)

    api.start()
    time.sleep(2)
    celery.start()

    try:
        api.join()
        celery.join()
    except KeyboardInterrupt:
        logger.warning("Shutting down...")
        api.terminate()
        celery.terminate()