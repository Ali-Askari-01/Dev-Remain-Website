from datetime import datetime, timezone

from fastapi import APIRouter

from models.schemas import HealthResponse

router = APIRouter(prefix="/v1", tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(status="ok", timestamp=datetime.now(timezone.utc))
