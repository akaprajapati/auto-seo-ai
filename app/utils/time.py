from datetime import datetime, timezone
import pytz

IST = pytz.timezone("Asia/Kolkata")

def utc_now():
    """Always return timezone-aware UTC datetime"""
    return datetime.now(timezone.utc)

def ist_now():
    """Return timezone-aware IST datetime (ONLY if explicitly needed)"""
    return datetime.now(IST)

def to_ist(dt: datetime) -> datetime:
    """Convert UTC datetime to IST"""
    if dt is None:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(IST)
