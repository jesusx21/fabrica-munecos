from .profiles import InMemoryProfilesStore
from .users import InMemoryUsersStore


class InMemoryDatabase:
    def __init__(self):
        self.profiles = InMemoryProfilesStore()
        self.users = InMemoryUsersStore()
