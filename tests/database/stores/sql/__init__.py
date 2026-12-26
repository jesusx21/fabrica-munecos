from sqlalchemy.ext.asyncio import create_async_engine

from tests import TestCase

from database import metadata
from database.stores.sql import SQLDatabase


class SQLTestCase(TestCase):
    async def async_set_up(self):
        await super().async_set_up()

        self._config.use_sql_database()
        self.engine = self.__create_engine()

        await self.clean_database()

        async with self.engine.begin() as connection:
            await connection.run_sync(metadata.create_all)

    async def async_tear_down(self):
        await super().async_tear_down()

        await self.clean_database()

    async def clean_database(self):
        async with self.engine.begin() as conn:
            await conn.run_sync(metadata.drop_all)

    def get_database(self):
        return SQLDatabase(self.engine)

    def __create_engine(self):
        sql_connection_uri = self._config.get_sql_database_connection_url()

        return create_async_engine(sql_connection_uri)
