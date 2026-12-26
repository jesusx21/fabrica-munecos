from uuid import UUID

from database.stores.errors import EmailAlreadyUsed, NotFound, UserNotFound
from database.stores.sql.store import SQLStore
from database.tables import Users
from domain.core import Password
from domain.entities import User


class SQLUsersStore(SQLStore):
    def __init__(self, database: object):
        super().__init__(database, Users)

    async def create(self, user: User):
        try:
            await self._find_one(email=user.email)

            raise EmailAlreadyUsed(user.email)
        except NotFound:
            pass

        return await self._create(
            names=user.names,
            last_names=user.last_names,
            email=user.email,
            password_hash=user.password.hash if user.password else None,
            password_salt=user.password.salt if user.password else None
        )

    async def find_by_id(self, user_id: UUID) -> User:
        try:
            return await self._find_by_id(user_id)
        except NotFound as error:
            raise UserNotFound(user_id) from error

    async def find_by_email(self, email: str):
        return await self._find_one(email=email)

    async def _find_one(self, **filters):
        try:
            return await super()._find_one(**filters)
        except NotFound as error:
            raise UserNotFound(**filters) from error

    def _build_entity(self, **kwargs) -> User:
        password = Password(
            hash=kwargs['password_hash'],
            salt=kwargs['password_salt']
        )
        user = User(
            id=kwargs['id'],
            names=kwargs['names'],
            last_names=kwargs['last_names'],
            email=kwargs['email'],
            created_at=kwargs['created_at'],
            updated_at=kwargs['updated_at'],
            password=password
        )

        return user
