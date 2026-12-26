from contextlib import asynccontextmanager

from sqlalchemy import Executable
from sqlalchemy.ext.asyncio import AsyncConnection, AsyncEngine

from .profiles import SQLProfilesStore
from .users import SQLUsersStore


class SQLDatabase:
    def __init__(self, engine: AsyncEngine, connection: AsyncConnection = None):
        self._engine = engine
        self._connection = connection

        self._initialize_stores()

    async def execute(self, statement: Executable):
        if self._connection is not None:
            return await self._run_in_transaction(self._connection, statement)

        async with self._engine.begin() as connection:
            return await self._run_in_transaction(connection, statement)

    @asynccontextmanager
    async def transaction(self):
        if self._connection is not None:
            yield self
        else:
            async with self._engine.begin() as connection:
                yield SQLDatabase(self._engine, connection)

    def _initialize_stores(self):
        self.profiles = SQLProfilesStore(self)
        self.users = SQLUsersStore(self)

    async def _run_in_transaction(self, connection: AsyncConnection, statement: Executable):
            cursor = await connection.execute(statement)

            return cursor.mappings()
