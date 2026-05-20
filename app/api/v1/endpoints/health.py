from fastapi import APIRouter

from app.core.config import settings
from app.schemas.common import Response

router = APIRouter()


@router.get("/health", summary="健康检查")
async def health() -> Response[dict]:
    return Response(data={"app": settings.APP_NAME, "env": settings.APP_ENV, "status": "ok"})
