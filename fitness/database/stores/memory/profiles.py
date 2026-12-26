from fitness.app.entities import Profile
from fitness.database.stores.errors import NotFound, ProfileNotFound
from fitness.database.stores.memory.store import InMemoryStore


class InMemoryProfilesStore(InMemoryStore[Profile]):
    def __init__(self):
        super().__init__('Profile')

    async def find_by_id(self, profile_id) -> Profile:
        try:
            return await super().find_by_id(profile_id)
        except NotFound:
            raise ProfileNotFound({ 'id': profile_id })
