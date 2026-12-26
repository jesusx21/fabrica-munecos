from contextlib import asynccontextmanager

from .profiles import InMemoryProfilesStore
from .users import InMemoryUsersStore


class InMemoryDatabase:
    def __init__(self):
        self.users = InMemoryUsersStore()
        self.profiles = InMemoryProfilesStore()

        self._is_transacting = False

    def is_transacting(self):
        return self._is_transacting

    @asynccontextmanager
    async def transaction(self):
        self._is_transacting = True

        try:
            yield self
        finally:
            self._is_transacting = False
