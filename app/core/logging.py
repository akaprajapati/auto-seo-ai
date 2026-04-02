from loguru import logger
import sys
from pathlib import Path

# 📁 Create logs directory
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# 🧹 Remove default logger
logger.remove()

# 🖥️ Console Logging (clean format)
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
           "<level>{level}</level> | "
           "<cyan>{name}:{function}:{line}</cyan> - "
           "<level>{message}</level>",
    level="INFO",
    colorize=True,
)

# 📄 General App Logs
logger.add(
    LOG_DIR / "app.log",
    rotation="10 MB",
    retention="10 days",
    compression="zip",
    level="INFO",
    encoding="utf-8",
)

# ❌ Error Logs (separate file)
logger.add(
    LOG_DIR / "error.log",
    rotation="5 MB",
    retention="15 days",
    compression="zip",
    level="ERROR",
    encoding="utf-8",
)

# ⚙️ Debug Logs (optional)
logger.add(
    LOG_DIR / "debug.log",
    rotation="5 MB",
    retention="5 days",
    compression="zip",
    level="DEBUG",
    encoding="utf-8",
)

# 🚀 Export logger
__all__ = ["logger"]