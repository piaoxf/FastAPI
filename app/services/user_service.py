from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password, verify_password
from app.exceptions import BizError
from app.models.user import User
from app.repositories.user_repo import UserRepository
from app.schemas.user import UserCreate


class UserService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.repo = UserRepository(db)

    async def register(self, data: UserCreate) -> User:
        if await self.repo.get_by_username(data.username):
            raise BizError("username already exists", code=40001)
        if await self.repo.get_by_email(data.email):
            raise BizError("email already exists", code=40002)
        user = User(
            email=data.email,
            username=data.username,
            full_name=data.full_name,
            hashed_password=hash_password(data.password),
        )
        return await self.repo.create(user)

    async def authenticate(self, username: str, password: str) -> User:
        user = await self.repo.get_by_username(username)
        if not user or not verify_password(password, user.hashed_password):
            raise BizError("invalid credentials", code=40101, status_code=401)
        if not user.is_active:
            raise BizError("user disabled", code=40301, status_code=403)
        return user
