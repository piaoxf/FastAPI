from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import create_access_token
from app.db.session import get_db
from app.schemas.common import Response, Token
from app.schemas.user import UserCreate, UserRead
from app.services.user_service import UserService

router = APIRouter()


@router.post("/register", response_model=Response[UserRead], summary="注册")
async def register(data: UserCreate, db: AsyncSession = Depends(get_db)) -> Response[UserRead]:
    user = await UserService(db).register(data)
    return Response(data=UserRead.model_validate(user))


@router.post("/login", response_model=Token, summary="登录获取 token")
async def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
) -> Token:
    user = await UserService(db).authenticate(form.username, form.password)
    return Token(access_token=create_access_token(user.id))
