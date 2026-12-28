from __future__ import annotations
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from .errors import EmailAlreadyRegistered, CouldNotCreateUser
from database.stores.errors import EmailAlreadyUsed
from domain.entities import Profile, User
from domain.entities.types import UserSex

if TYPE_CHECKING:
    from database.stores.types import Database


class CreateUser:
    def __init__(
        self,
        database: Database,
        email: str,
        password: str,
        names: str,
        last_names: str,
        birthdate: date = None,
        sex: UserSex = None,
        height: int = None,
        weight: Decimal = None
    ):
        self._database = database
        self._email = email
        self._password = password
        self._names = names
        self._last_names = last_names
        self._birthdate = birthdate
        self._sex = sex
        self._height = height
        self._weight = weight

    async def execute(self):
        async with self._database.transaction() as database:
            user = await self._create_user(database)
            profile = await self._create_profile(database, user)

            return user, profile

    async def _create_user(self, database: Database) -> User:
        user = User(
            names=self._names,
            last_names=self._last_names,
            email=self._email
        )

        user.add_password(self._password)

        try:
            return await database.users.create(user)
        except EmailAlreadyUsed:
            raise EmailAlreadyRegistered(self._email)
        except Exception as error:
            raise CouldNotCreateUser(error)

    async def _create_profile(self, database: Database, user: User) -> Profile:
        profile = Profile(
            name=user.full_name,
            sex=self._sex,
            birthdate=self._birthdate,
            height=self._height,
            weight=self._weight,
            user_id=user.id
        )

        try:
            return await database.profiles.create(profile)
        except Exception as error:
            raise CouldNotCreateUser(error)
