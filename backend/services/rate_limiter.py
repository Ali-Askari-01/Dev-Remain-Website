from datetime import datetime, timezone

from sqlalchemy.orm import Session

from models.db_models import ContactRateLimit


def is_rate_limited(db: Session, ip: str | None, max_per_hour: int = 3) -> bool:
    if not ip:
        return False

    now = datetime.now(timezone.utc)
    record = db.get(ContactRateLimit, ip)

    if not record:
        return False

    window_age = (now - record.window_start.replace(tzinfo=timezone.utc)).total_seconds()
    if window_age > 3600:
        return False

    return record.request_count >= max_per_hour


def record_submission(db: Session, ip: str | None) -> None:
    if not ip:
        return

    now = datetime.now(timezone.utc)
    record = db.get(ContactRateLimit, ip)

    if not record:
        record = ContactRateLimit(ip_address=ip, request_count=1, window_start=now)
        db.add(record)
    else:
        window_age = (now - record.window_start.replace(tzinfo=timezone.utc)).total_seconds()
        if window_age > 3600:
            record.request_count = 1
            record.window_start = now
        else:
            record.request_count += 1

    db.commit()
