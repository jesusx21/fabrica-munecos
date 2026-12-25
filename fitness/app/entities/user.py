from datetime import datetime
from uuid import UUID

from domain.core import Password
from fitness.app.core import Entity
from fitness.app.entities.errors import MissingPassword, InvalidPasswordValue, PasswordAlreadySet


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

    def add_password(self, raw_password: str = None, password: Password = None):
        if raw_password is None and password is None:
            raise MissingPassword()
        elif raw_password is not None and password is not None:
            raise InvalidPasswordValue()
        elif raw_password is not None and password is None:
            password = Password.encode(raw_password)

        self.password = password

    def does_password_match(self, raw_password: str):
        return self.password.verify(raw_password)
