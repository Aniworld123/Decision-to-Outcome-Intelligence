from datetime import datetime, timezone

from fastapi import APIRouter

router = APIRouter()


@router.get("/health", summary="Service health check")
async def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "opsmind-api",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
