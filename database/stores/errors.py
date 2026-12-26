from copy import deepcopy

from sqlalchemy.orm.exc import NoResultFound

from database.errors import DatabaseError


class DatabaseDriverNotSupported(DatabaseError):
    def __init__(self, driver: str):
        super().__init__(info = { 'driver': driver })


class InvalidData(DatabaseError):
    def __init__(self, data: dict, error: Exception = None):
        info = deepcopy(data)

        super().__init__(
            error,
            'Invalid data received.',
            info
        )


class EmailAlreadyUsed(InvalidData):
    def __init__(self, email):
        super().__init__({ 'email': email })

        self.message = 'Email was already used.'


class InvalidId(InvalidData):
    def __init__(self, id):
        super().__init__({ 'id': id })

        self.message = 'Id must be a UUID.'


class NotFound(DatabaseError):
    def __init__(self, message: str | None = None, **kwargs):
        super().__init__(message=message or 'Resource not found', info=kwargs)


class ProfileNotFound(NotFound):
    def __init__(self, error = None, **kwargs):
        super().__init__(message=f'Profile not found', query=kwargs, error=error)


class UserNotFound(NotFound):
    def __init__(self, error = None, **kwargs):
        super().__init__(message=f'User not found', query=kwargs, error=error)
