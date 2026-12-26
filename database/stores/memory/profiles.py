from .store import InMemoryStore
from database.stores.errors import NotFound, ProfileNotFound
from domain.entities import Profile

class InMemoryProfilesStore(InMemoryStore[Profile]):
    def __init__(self):
        super().__init__('Profile')

    async def find_by_id(self, profile_id) -> Profile:
        try:
            return await super().find_by_id(profile_id)
        except NotFound:
            raise ProfileNotFound({ 'id': profile_id })
