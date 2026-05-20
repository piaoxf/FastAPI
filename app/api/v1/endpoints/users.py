from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_superuser, get_current_user
from app.db.session import get_db
from app.models.user import User
from app.repositories.user_repo import UserRepository
from app.schemas.common import Page, Response
from app.schemas.user import UserRead

router = APIRouter()


@router.get("/me", response_model=Response[UserRead], summary="当前用户")
async def me(current: User = Depends(get_current_user)) -> Response[UserRead]:
    return Response(data=UserRead.model_validate(current))


@router.get("", response_model=Response[Page[UserRead]], summary="用户列表（管理员）")
async def list_users(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    _: User = Depends(get_current_superuser),
) -> Response[Page[UserRead]]:
    users = await UserRepository(db).list(offset=(page - 1) * size, limit=size)
    items = [UserRead.model_validate(u) for u in users]
    return Response(data=Page(items=items, total=len(items), page=page, size=size))
