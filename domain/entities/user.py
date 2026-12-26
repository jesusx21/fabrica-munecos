from datetime import datetime
from uuid import UUID

from domain.core import Entity, Password


class User(Entity):
    def __init__(
        self,
        names: str,
        last_names: str,
        email: str,
        id: UUID = None,
        password: Password = None,
        created_at: datetime = None,
        updated_at: datetime = None
    ):
        super().__init__(id, created_at, updated_at)

        self.names = names
        self.last_names = last_names
        self.email = email
        self.password = password

    @property
    def full_name(self):
        return f"{self.names} {self.last_names}"

    def add_password(self, raw_password: str):
        self.password = Password.encode(raw_password)

    def does_password_match(self, raw_password: str):
        return self.password.verify(raw_password)
