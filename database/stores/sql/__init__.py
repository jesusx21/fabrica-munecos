from sqlalchemy import Executable
from sqlalchemy.ext.asyncio import AsyncEngine

from .profiles import SQLProfilesStore
from .users import SQLUsersStore


class SQLDatabase:
    def __init__(self, engine: AsyncEngine):
        self._engine = engine

        self.profiles = SQLProfilesStore(self)
        self.users = SQLUsersStore(self)

    async def execute(self, statement: Executable):
        async with self._engine.begin() as connection:
            cursor = await connection.execute(statement)

            return cursor.mappings()
