from .users import InMemoryUsersStore


class InMemoryDatabase:
    def __init__(self):
        self.users = InMemoryUsersStore()
