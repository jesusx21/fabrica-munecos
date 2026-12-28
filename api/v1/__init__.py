from __future__ import annotations
from typing import TYPE_CHECKING

from .users import UsersResource

if TYPE_CHECKING:
    from api import FitnessMachineApp


class FitnessMachineAPI:
    def __init__(self, app: FitnessMachineApp):
        self.__app = app
        self.__database = app.get_database()

    def install(self):
        users_resource = UsersResource(self.__database)

        self.__app.register_resource('sign-up', users_resource)
