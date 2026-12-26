from .store import InMemoryStore
from database.stores.errors import EmailAlreadyUsed, NotFound, UserNotFound
from domain.entities import User


class InMemoryUsersStore(InMemoryStore[User]):
    def __init__(self):
        super().__init__('User')

    async def create(self, user):
        try:
            await self.find_by_email(user.email)
        except UserNotFound:
            return await super().create(user)
        else:
            raise EmailAlreadyUsed(user.email)

    async def find_by_email(self, email) -> User:
        try:
            return await self._find_one(email=email)
        except NotFound:
            raise UserNotFound(email=email)

    async def find_by_id(self, user_id) -> User:
        try:
            return await super().find_by_id(user_id)
        except NotFound:
            raise UserNotFound(id=user_id)

    async def _find_one(self, **filters):
        try:
            return await super()._find_one(**filters)
        except NotFound as error:
            raise UserNotFound(**filters) from error
