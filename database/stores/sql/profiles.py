from uuid import UUID

from database.stores.errors import NotFound, ProfileNotFound
from database.stores.sql.store import SQLStore
from database.tables import Profiles
from domain.entities import Profile
from domain.entities.types import UserSex


class SQLProfilesStore(SQLStore):
    def __init__(self, database: object):
        super().__init__(database, Profiles)

    async def create(self, profile: Profile):
        return await self._create(
            name=profile.name,
            birthdate=profile.birthdate,
            height=profile.height,
            weight=profile.weight,
            sex=profile.sex.value,
            user_id=profile.user_id
        )

    async def find_by_id(self, profile_id: UUID) -> Profile:
        try:
            return await self._find_by_id(profile_id)
        except NotFound as error:
            raise ProfileNotFound(profile_id) from error

    async def _find_one(self, **filters):
        try:
            return await super()._find_one(**filters)
        except NotFound as error:
            raise ProfileNotFound(**filters) from error

    def _build_entity(self, **kwargs) -> Profile:
        profile = Profile(
            id=kwargs['id'],
            name=kwargs['name'],
            birthdate=kwargs['birthdate'],
            height=kwargs['height'],
            weight=kwargs['weight'],
            sex=UserSex(kwargs['sex']),
            user_id=kwargs['user_id'],
            created_at=kwargs['created_at'],
            updated_at=kwargs['updated_at']
        )

        return profile
